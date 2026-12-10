interface Env {
  ASSETS: Fetcher;
  BACKEND_URL: string;
}

const DEFAULT_BACKEND_ORIGIN = "https://smritishuddhi-889339834867.asia-south1.run.app";

function resolveBackendUrl(requestUrl: URL, env: Env): URL {
  const baseOrigin = (env.BACKEND_URL || DEFAULT_BACKEND_ORIGIN).replace(/\/+$/, "");
  return new URL(`${baseOrigin}${requestUrl.pathname}${requestUrl.search}`);
}

function buildUpstreamHeaders(request: Request, requestUrl: URL): Headers {
  const headers = new Headers(request.headers);
  // Let Workers runtime set Host/SNI to upstreamUrl.host while forwarding original host/proto.
  headers.delete("host");
  headers.set("X-Forwarded-Host", requestUrl.host);
  headers.set("X-Forwarded-Proto", requestUrl.protocol.replace(":", ""));
  return headers;
}

function applySecurityHeaders(response: Response, pathname: string): Response {
  const headers = new Headers(response.headers);
  headers.set("X-Content-Type-Options", "nosniff");
  headers.set("Referrer-Policy", "strict-origin-when-cross-origin");
  if (pathname === "/" || pathname.endsWith(".html")) {
    headers.set("Cache-Control", "no-cache, no-store, must-revalidate");
  } else if (pathname.startsWith("/static/")) {
    headers.set("Cache-Control", "public, max-age=3600");
  }
  return new Response(response.body, {
    status: response.status,
    statusText: response.statusText,
    headers,
  });
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const requestUrl = new URL(request.url);
    const { pathname } = requestUrl;

    // Proxy API requests, WebSocket upgrades, and fallback uploads to Google Cloud Run backend.
    if (pathname.startsWith("/api/") || pathname === "/ws" || pathname.startsWith("/static/uploads/")) {
      const upstreamUrl = resolveBackendUrl(requestUrl, env);
      const upstreamHeaders = buildUpstreamHeaders(request, requestUrl);
      const isPublicEdgeCacheable =
        request.method === "GET" &&
        (pathname === "/api/v1/news" || pathname === "/api/v1/health") &&
        !requestUrl.searchParams.has("nocache");

      try {
        if (isPublicEdgeCacheable && typeof caches !== "undefined") {
          const edgeCache = caches.default;
          const cacheKey = new Request(upstreamUrl.toString(), { method: "GET" });
          const cached = await edgeCache.match(cacheKey);
          if (cached) {
            return cached;
          }
          const upstreamRequest = new Request(upstreamUrl.toString(), {
            method: "GET",
            headers: upstreamHeaders,
            redirect: "manual",
          });
          const upstreamResponse = await fetch(upstreamRequest);
          if (upstreamResponse.ok) {
            const respHeaders = new Headers(upstreamResponse.headers);
            respHeaders.set("Cache-Control", "public, max-age=45, s-maxage=45, stale-while-revalidate=120");
            const cacheableResp = new Response(upstreamResponse.body, {
              status: upstreamResponse.status,
              statusText: upstreamResponse.statusText,
              headers: respHeaders,
            });
            await edgeCache.put(cacheKey, cacheableResp.clone());
            return cacheableResp;
          }
          return upstreamResponse;
        }

        const upstreamRequest = new Request(upstreamUrl.toString(), {
          method: request.method,
          headers: upstreamHeaders,
          body: request.method === "GET" || request.method === "HEAD" ? undefined : request.body,
          redirect: "manual",
        });
        const upstreamResponse = await fetch(upstreamRequest);
        // Return WebSocket 101 Switching Protocols response directly untouched.
        if (upstreamResponse.status === 101) {
          return upstreamResponse;
        }
        return upstreamResponse;
      } catch (err) {
        const message = err instanceof Error ? err.message : String(err);
        return Response.json(
          {
            detail: "Backend service temporarily unreachable from edge proxy",
            error: message,
          },
          { status: 502 },
        );
      }
    }

    if (pathname === "/favicon.ico") {
      const iconSvg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b1220"/><text x="50%" y="54%" dominant-baseline="middle" text-anchor="middle" font-family="Georgia,serif" font-weight="bold" font-size="34" fill="#f59e0b">S</text></svg>`;
      return new Response(iconSvg, {
        status: 200,
        headers: {
          "Content-Type": "image/svg+xml",
          "Cache-Control": "public, max-age=86400",
        },
      });
    }

    const assetResponse = await env.ASSETS.fetch(request);
    return applySecurityHeaders(assetResponse, pathname);
  },
};
