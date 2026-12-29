<?php
declare(strict_types=1);
require_once __DIR__ . '/includes/blog-functions.php';
$pdo = db();
$categorySlug = slugify((string) ($_GET['slug'] ?? ''));
$stmt = $pdo->prepare('SELECT * FROM blog_categories WHERE slug=? LIMIT 1');
$stmt->execute([$categorySlug]);
$category = $stmt->fetch();
if (!$category) { http_response_code(404); $pageTitle='Category Not Found'; $heading='Category Not Found'; $breadcrumb='Not Found'; $listHeading='No category found'; } else { $pageTitle=$category['name'].' Articles | Sparsh Homoeopathic Clinic'; $metaDescription=$category['description'] ?: 'Health articles in '.$category['name']; $heading=$category['name']; $breadcrumb=$category['name']; $listHeading=$category['name'].' articles'; }
$canonical = $category ? category_url($category) : blog_url('blog');
require __DIR__ . '/includes/blog-list-view.php';
