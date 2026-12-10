import chat from "./chat.js";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (url.pathname === "/api/chat") {
      return chat.fetch(request, env);
    }

    if (url.pathname === "/ar" || url.pathname === "/ar/" || url.pathname === "/ar/index.html" || url.pathname === "/index.html") {
      url.pathname = "/";
      return Response.redirect(url, 301);
    }

    // Serve the Google Search Console verification file directly: the assets
    // handler rewrites *.html paths with a 307, which breaks the file check.
    if (url.pathname === "/googleb1ff1a6eb8d3e7af.html") {
      return new Response("google-site-verification: googleb1ff1a6eb8d3e7af.html\n", {
        headers: {
          "content-type": "text/html; charset=utf-8",
          "cache-control": "public, max-age=3600",
        },
      });
    }

    const legacyRoutes = ["/index_old", "/index_old2", "/index_old3", "/zakaa-portfolio-selected"];
    const legacyPath = url.pathname.replace(/\.html$/, "");
    if (legacyRoutes.includes(legacyPath)) {
      url.pathname = "/";
      url.search = "";
      return Response.redirect(url, 301);
    }

    const retiredPages = {
      "/employee-monitoring-arabic-interface": "/worktracker",
      "/ar/employee-monitoring-arabic-interface": "/ar/worktracker",
    };
    const retiredPath = url.pathname.replace(/\.html$/, "").replace(/\/$/, "");
    if (retiredPages[retiredPath]) {
      url.pathname = retiredPages[retiredPath];
      url.search = "";
      return Response.redirect(url, 301);
    }

    if (url.pathname === "/en/index.html") {
      url.pathname = "/en/";
      return Response.redirect(url, 301);
    }

    if (url.pathname.startsWith("/ar/") || url.pathname === "/en" || url.pathname.startsWith("/en/")) {
      if (request.method !== "GET" && request.method !== "HEAD") {
        return new Response("Method not allowed", {
          status: 405,
          headers: { Allow: "GET, HEAD" },
        });
      }
    }

    return env.ASSETS.fetch(request);
  },
};
