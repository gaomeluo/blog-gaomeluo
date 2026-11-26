const SECRET = 'blog-size-fix-20261126';

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json; charset=utf-8' }
  });
}

async function run(bucket, pageLimit, cursor) {
  let scanned = 0;
  let fixed = 0;
  let skipped = 0;
  let nextCursor = null;
  const errors = [];
  let current = cursor || null;

  do {
    const opts = { prefix: 'i/', limit: Math.min(pageLimit, 1000), include: ['customMetadata'] };
    if (current) opts.cursor = current;
    const listed = await bucket.list(opts);

    for (const o of listed.objects) {
      scanned++;
      const meta = o.customMetadata || {};
      const realSize = Number(o.size || 0);
      const recorded = Number(meta.size || 0);
      if (recorded === realSize && meta.filename && meta.content_type) {
        skipped++;
        continue;
      }
      try {
        const obj = await bucket.get(o.key);
        if (!obj) throw new Error('object missing');
        const body = await obj.arrayBuffer();
        const next = {
          ...meta,
          size: String(realSize),
          filename: meta.filename || o.key.slice('i/'.length),
          content_type: meta.content_type || obj.httpMetadata?.contentType || 'application/octet-stream',
          created_at: meta.created_at || String(Date.now())
        };
        await bucket.put(o.key, body, {
          contentType: next.content_type,
          customMetadata: next
        });
        fixed++;
      } catch (e) {
        if (errors.length < 20) errors.push({ key: o.key, error: String(e && e.message || e) });
      }
    }
    nextCursor = listed.truncated ? listed.cursor : null;
    current = null;
  } while (nextCursor && scanned < pageLimit);

  return { scanned, fixed, skipped, nextCursor, done: !nextCursor, errors };
}

export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.searchParams.get('token') !== SECRET) return json({ error: 'unauthorized' }, 401);
  const pageLimit = Math.max(1, Math.min(200, Number(url.searchParams.get('limit') || 100)));
  const cursor = url.searchParams.get('cursor') || null;
  try {
    return json({ ok: true, ...(await run(context.env.FIXBUCKET, pageLimit, cursor)) });
  } catch (e) {
    return json({ ok: false, error: String(e && e.message || e) }, 500);
  }
}
