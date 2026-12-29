<?php
$page = max(1, (int) ($_GET['page'] ?? 1));
$perPage = 6;
$offset = ($page - 1) * $perPage;
$where = published_condition();
$params = [];
if (!empty($categorySlug)) {
    $where .= ' AND c.slug = ?';
    $params[] = $categorySlug;
}
if (!empty($searchTerm)) {
    $where .= ' AND (p.title LIKE ? OR p.short_description LIKE ? OR p.content LIKE ?)';
    $like = '%' . $searchTerm . '%';
    array_push($params, $like, $like, $like);
}
$countStmt = $pdo->prepare("SELECT COUNT(*) FROM blog_posts p LEFT JOIN blog_categories c ON c.id=p.category_id WHERE {$where}");
$countStmt->execute($params);
$total = (int) $countStmt->fetchColumn();
$pages = max(1, (int) ceil($total / $perPage));
if ($page > $pages) { $page = $pages; $offset = ($page - 1) * $perPage; }
$stmt = $pdo->prepare("SELECT p.*,c.name category_name,c.slug category_slug FROM blog_posts p LEFT JOIN blog_categories c ON c.id=p.category_id WHERE {$where} ORDER BY p.published_at DESC,p.id DESC LIMIT {$perPage} OFFSET {$offset}");
$stmt->execute($params);
$posts = $stmt->fetchAll();
$categories = get_categories($pdo, true);
$recent = get_recent_posts($pdo, 4);

require __DIR__ . '/site-header.php';
?>
<main class="dynamic-blog-main"><div class="container">
    <div class="dynamic-blog-toolbar"><div><span class="pbmit-subtitle">Sparsh Health Insights</span><h2><?= e($listHeading ?? 'Latest health articles') ?></h2></div><form class="dynamic-blog-search" action="<?= e(blog_url('blog/search')) ?>" method="get"><label class="screen-reader-text" for="blog-search">Search articles</label><input id="blog-search" type="search" name="q" value="<?= e($searchTerm ?? '') ?>" placeholder="Search health articles…" maxlength="100" required><button type="submit">Search</button></form></div>
    <div class="dynamic-blog-layout"><section><div class="dynamic-blog-grid">
        <?php foreach ($posts as $post): ?><article class="dynamic-blog-card"><a class="dynamic-blog-card-image" href="<?= e(post_url($post)) ?>"><img src="<?= e(image_url($post['featured_image'])) ?>" alt="<?= e($post['title']) ?>" loading="lazy"></a><div class="dynamic-blog-card-content"><div class="dynamic-blog-meta"><?php if ($post['category_name']): ?><a href="<?= e(category_url($post)) ?>"><?= e($post['category_name']) ?></a><?php endif; ?><span><?= e(date('d M Y', strtotime($post['published_at']))) ?></span><span>By <?=e($post['author_name'])?></span></div><h2><a href="<?= e(post_url($post)) ?>"><?= e($post['title']) ?></a></h2><p><?= e($post['short_description'] ?: excerpt($post['content'])) ?></p><a class="dynamic-blog-read" href="<?= e(post_url($post)) ?>">Read More</a></div></article><?php endforeach; ?>
    </div><?php if (!$posts): ?><div class="dynamic-empty"><h3>No articles found</h3><p>Try another search or browse all blog posts.</p></div><?php endif; ?>
    <?php if ($pages > 1): ?><nav class="dynamic-pagination" aria-label="Blog pages"><?php for ($i=1;$i<=$pages;$i++): $query=$_GET;$query['page']=$i; ?><a class="<?= $i===$page?'current':'' ?>" href="?<?= e(http_build_query($query)) ?>"><?= $i ?></a><?php endfor; ?></nav><?php endif; ?></section>
    <aside class="dynamic-blog-sidebar"><div class="widget"><h3 class="widget-title">Categories</h3><ul><?php foreach ($categories as $category): ?><li><a href="<?= e(category_url($category)) ?>"><?= e($category['name']) ?></a> <span>(<?= (int)$category['post_count'] ?>)</span></li><?php endforeach; ?></ul></div><div class="widget"><h3 class="widget-title">Recent Posts</h3><ul><?php foreach ($recent as $item): ?><li><a class="dynamic-recent" href="<?= e(post_url($item)) ?>"><img src="<?= e(image_url($item['featured_image'])) ?>" alt=""><strong><?= e($item['title']) ?></strong></a></li><?php endforeach; ?></ul></div></aside>
    </div></div></main>
<?php require __DIR__ . '/site-footer.php'; ?>
