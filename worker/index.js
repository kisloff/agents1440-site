// Sends www.agents1440.com to agents1440.com, serves the site from docs/ otherwise.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === "www.agents1440.com") {
      url.hostname = "agents1440.com";
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};
