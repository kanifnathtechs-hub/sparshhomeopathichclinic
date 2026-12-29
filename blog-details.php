<?php
declare(strict_types=1);
require_once __DIR__ . '/includes/blog-functions.php';
$pdo = db();
$slug = slugify((string) ($_GET['slug'] ?? ''));
$stmt = $pdo->prepare('SELECT p.*,c.name category_name,c.slug category_slug FROM blog_posts p LEFT JOIN blog_categories c ON c.id=p.category_id WHERE p.slug=? AND '.published_condition().' LIMIT 1');
$stmt->execute([$slug]);
$post = $stmt->fetch();
if (!$post) { http_response_code(404); $pageTitle='Article Not Found | Sparsh Homoeopathic Clinic'; $metaDescription='The requested article could not be found.'; $heading='Article Not Found'; $breadcrumb='Not Found'; require __DIR__.'/includes/site-header.php'; echo '<main class="dynamic-blog-main"><div class="container dynamic-empty"><h2>Article not found</h2><p>The article may have moved or is not published.</p><a class="pbmit-btn" href="'.e(blog_url('blog')).'">View All Blogs</a></div></main>'; require __DIR__.'/includes/site-footer.php'; exit; }
$pageTitle = $post['meta_title'] ?: $post['title'].' | Sparsh Homoeopathic Clinic';
$metaDescription = $post['meta_description'] ?: ($post['short_description'] ?: excerpt($post['content']));
$metaKeywords = $post['meta_keywords'] ?? '';
$canonical = post_url($post);
$heading = $post['title'];
$breadcrumb = $post['title'];
$ogTitle = $post['og_title'] ?: $pageTitle;
$ogDescription = $post['og_description'] ?: $metaDescription;
$ogImage = image_url($post['og_image'] ?: $post['featured_image']);
$ogType = 'article';
$customSchema = trim((string) ($post['schema_json'] ?? ''));
$schemaData = $customSchema !== '' ? json_decode($customSchema, true) : null;
if (!is_array($schemaData)) {
    $schemaData = [
        '@context' => 'https://schema.org',
        '@type' => $post['schema_type'] ?: 'BlogPosting',
        'headline' => $post['title'],
        'description' => $metaDescription,
        'image' => [$ogImage],
        'datePublished' => date(DATE_ATOM, strtotime($post['published_at'])),
        'dateModified' => date(DATE_ATOM, strtotime($post['updated_at'])),
        'author' => ['@type' => 'Organization', 'name' => $post['author_name']],
        'publisher' => ['@type' => 'Organization', 'name' => 'Sparsh Homoeopathic Clinic', 'logo' => ['@type' => 'ImageObject', 'url' => image_url('assets/img/logo/sparsh-logo.png')]],
        'mainEntityOfPage' => ['@type' => 'WebPage', '@id' => $canonical],
    ];
}
$tagStmt=$pdo->prepare('SELECT t.* FROM blog_tags t JOIN blog_post_tags pt ON pt.tag_id=t.id WHERE pt.post_id=? ORDER BY t.name');$tagStmt->execute([$post['id']]);$tags=$tagStmt->fetchAll();
$relStmt=$pdo->prepare('SELECT p.*,c.name category_name,c.slug category_slug FROM blog_posts p LEFT JOIN blog_categories c ON c.id=p.category_id WHERE '.published_condition().' AND p.id<>? AND (p.category_id=? OR p.id IN (SELECT pt2.post_id FROM blog_post_tags pt2 WHERE pt2.tag_id IN (SELECT pt.tag_id FROM blog_post_tags pt WHERE pt.post_id=?))) ORDER BY (p.category_id=?) DESC,p.published_at DESC LIMIT 2');$relStmt->execute([$post['id'],$post['category_id'],$post['id'],$post['category_id']]);$related=$relStmt->fetchAll();
$recent=get_recent_posts($pdo,4,(int)$post['id']);$categories=get_categories($pdo,true);
require __DIR__.'/includes/site-header.php';
?>
<main class="dynamic-blog-main"><div class="container"><div class="dynamic-blog-layout"><article class="dynamic-post"><header class="dynamic-post-header"><div class="dynamic-blog-meta"><?php if($post['category_name']):?><a href="<?=e(blog_url('blog-category.php?slug='.rawurlencode($post['category_slug'])))?>"><?=e($post['category_name'])?></a><?php endif;?><span><?=e(date('d F Y',strtotime($post['published_at'])))?></span><span>By <?=e($post['author_name'])?></span></div></header><img class="dynamic-post-image" src="<?=e(image_url($post['featured_image']))?>" alt="<?=e($post['title'])?>"><div class="dynamic-post-content"><?=render_post_content($post['content'])?></div><?php if($tags):?><div class="dynamic-tags"><?php foreach($tags as $tag):?><span><?=e($tag['name'])?></span><?php endforeach;?></div><?php endif;?><?php if($related):?><section class="dynamic-related"><h2>Related Posts</h2><div class="dynamic-blog-grid"><?php foreach($related as $item):?><article class="dynamic-blog-card"><a class="dynamic-blog-card-image" href="<?=e(post_url($item))?>"><img src="<?=e(image_url($item['featured_image']))?>" alt="<?=e($item['title'])?>"></a><div class="dynamic-blog-card-content"><h2><a href="<?=e(post_url($item))?>"><?=e($item['title'])?></a></h2><p><?=e($item['short_description'])?></p></div></article><?php endforeach;?></div></section><?php endif;?></article><aside class="dynamic-blog-sidebar"><div class="widget"><h3 class="widget-title">Categories</h3><ul><?php foreach($categories as $category):?><li><a href="<?=e(blog_url('blog-category.php?slug='.rawurlencode($category['slug'])))?>"><?=e($category['name'])?></a> (<?=(int)$category['post_count']?>)</li><?php endforeach;?></ul></div><div class="widget"><h3 class="widget-title">Recent Posts</h3><ul><?php foreach($recent as $item):?><li><a class="dynamic-recent" href="<?=e(post_url($item))?>"><img src="<?=e(image_url($item['featured_image']))?>" alt=""><strong><?=e($item['title'])?></strong></a></li><?php endforeach;?></ul></div></aside></div></div></main>
<?php require __DIR__.'/includes/site-footer.php'; ?>
