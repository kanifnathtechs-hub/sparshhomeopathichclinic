<?php
declare(strict_types=1);
require_once __DIR__ . '/includes/blog-functions.php';
$pdo = db();
$pageTitle = 'Homeopathy & Wellness Blog | Sparsh Homoeopathic Clinic Pune';
$metaDescription = 'Read practical homeopathy, wellness and healthy-living articles from Sparsh Homoeopathic Clinic in Hadapsar, Pune.';
$canonical = blog_url('blog');
$heading = 'Health & Homeopathy Blog';
$breadcrumb = 'Blog';
$listHeading = 'Latest health articles';
require __DIR__ . '/includes/blog-list-view.php';
