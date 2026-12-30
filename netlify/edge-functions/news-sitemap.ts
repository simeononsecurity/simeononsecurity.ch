const newsWindowMs = 48 * 60 * 60 * 1000;

type Origin = { next: () => Promise<Response> };

export function removeExpiredNews(xml: string, now: number): string {
  // Hugo emits one <url> per entry and escapes XML in all authored fields.
  return xml.replace(/<url>[\s\S]*?<\/url>/g, (entry) => {
    const timestamp = entry.match(/<news:publication_date>([^<]+)<\/news:publication_date>/)?.[1];
    const published = Date.parse(timestamp ?? "");
    return published > now - newsWindowMs && published <= now ? entry : "";
  });
}

export default async function newsSitemap(request: Request, origin: Origin): Promise<Response> {
  const response = await origin.next();
  if (response.status !== 200 || (request.method !== "GET" && request.method !== "HEAD")) {
    return response;
  }

  const headers = new Headers(response.headers);
  for (const header of ["content-encoding", "content-length", "etag", "last-modified", "x-nf-etag"]) {
    headers.delete(header);
  }
  for (const header of ["cache-control", "cdn-cache-control", "netlify-cdn-cache-control"]) {
    headers.set(header, "no-store");
  }
  headers.set("content-type", "application/xml; charset=utf-8");

  const body = request.method === "HEAD" ? null : removeExpiredNews(await response.text(), Date.now());
  return new Response(body, { status: 200, headers });
}

export const config = { path: "/news.xml" };
