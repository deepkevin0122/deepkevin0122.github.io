import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';
import { SITE } from '../data/site';

export async function GET(context) {
  const posts = (await getCollection('blog', ({ data }) => !data.draft)).sort((a, b) =>
    (b.data.datetime || b.data.date).localeCompare(a.data.datetime || a.data.date)
  );
  return rss({
    title: `${SITE.name} (${SITE.chineseName}) — Blog`,
    description: SITE.description,
    site: context.site || SITE.siteUrl,
    items: posts.map((post) => ({
      title: post.data.title,
      pubDate: new Date(post.data.datetime || post.data.date),
      description: post.data.summary,
      link: `/blog/${post.id}/`,
    })),
  });
}
