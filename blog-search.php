<?php
declare(strict_types=1);
require_once __DIR__ . '/includes/blog-functions.php';
$pdo = db();
$searchTerm = trim(mb_substr((string) ($_GET['q'] ?? ''), 0, 100));
$pageTitle = ($searchTerm ? 'Search: ' . $searchTerm : 'Blog Search') . ' | Sparsh Homoeopathic Clinic';
$metaDescription = 'Search health and homeopathy articles from Sparsh Homoeopathic Clinic.';
$heading = 'Blog Search';
$breadcrumb = 'Search';
$listHeading = $searchTerm ? 'Results for “' . $searchTerm . '”' : 'Search articles';
$canonical = blog_url('blog/search?q=' . rawurlencode($searchTerm));
require __DIR__ . '/includes/blog-list-view.php';
