<?php
$adminTitle = $adminTitle ?? 'Blog Admin';
$flash = consume_flash();
$currentPage = basename($_SERVER['PHP_SELF'] ?? '');
$isPosts = in_array($currentPage, ['posts.php', 'add-post.php', 'edit-post.php'], true);
?>
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title><?= e($adminTitle) ?> | Sparsh Blog Admin</title>
    <link rel="shortcut icon" href="<?= e(blog_url('logo.png')) ?>">
    <link rel="stylesheet" href="<?= e(blog_url('assets/css/bootstrap.min.css')) ?>">
    <link rel="stylesheet" href="<?= e(blog_url('assets/css/all.min.css')) ?>">
    <link rel="stylesheet" href="<?= e(blog_url('blog-assets/admin.css?v=20260804-2')) ?>">
</head>
<body class="admin-body">
<div class="admin-shell">
    <aside class="admin-sidebar">
        <a class="admin-brand" href="/admin-blog/dashboard.php">
            <span class="admin-brand-logo"><img src="<?= e(blog_url('assets/img/logo/sparsh-logo.png')) ?>" alt="Sparsh Homoeopathic Clinic"></span>
            <span class="admin-brand-copy"><strong>Sparsh</strong><small>Blog Studio</small></span>
        </a>
        <nav class="admin-nav" aria-label="Admin navigation">
            <span class="admin-nav-label">Workspace</span>
            <a class="<?= $currentPage === 'dashboard.php' ? 'active' : '' ?>" href="/admin-blog/dashboard.php"><i class="fa-solid fa-table-cells-large"></i><span>Dashboard</span></a>
            <a class="<?= $isPosts ? 'active' : '' ?>" href="/admin-blog/posts.php"><i class="fa-solid fa-file-lines"></i><span>All Posts</span></a>
            <a class="<?= $currentPage === 'categories.php' ? 'active' : '' ?>" href="/admin-blog/categories.php"><i class="fa-solid fa-folder-open"></i><span>Categories</span></a>
            <a class="<?= $currentPage === 'tags.php' ? 'active' : '' ?>" href="/admin-blog/tags.php"><i class="fa fa-tags"></i><span>Tags</span></a>
            <span class="admin-nav-label">Account</span>
            <a class="<?= $currentPage === 'change-password.php' ? 'active' : '' ?>" href="/admin-blog/change-password.php"><i class="fa fa-key"></i><span>Change Password</span></a>
            <span class="admin-nav-label">Website</span>
            <a href="/blog" target="_blank" rel="noopener"><i class="fa-solid fa-arrow-up-right-from-square"></i><span>View Live Blog</span></a>
        </nav>
        <div class="admin-sidebar-footer">
            <div class="admin-user-avatar"><?= e(strtoupper(substr((string) ($_SESSION['admin_name'] ?? 'A'), 0, 1))) ?></div>
            <div><strong><?= e($_SESSION['admin_name'] ?? 'Admin') ?></strong><small>Administrator</small></div>
            <a class="admin-logout" href="/admin-blog/logout.php" title="Logout"><i class="fa-solid fa-right-from-bracket"></i></a>
        </div>
    </aside>
    <div class="admin-workspace">
        <header class="admin-topbar">
            <button class="admin-menu-toggle" type="button" aria-label="Toggle menu" onclick="document.body.classList.toggle('admin-menu-open')"><i class="fa fa-bars"></i></button>
            <div><span class="admin-eyebrow">Content management</span><h1><?= e($adminTitle) ?></h1></div>
            <div class="admin-top-actions">
                <a class="admin-icon-btn" href="/blog" target="_blank" rel="noopener" title="Open website"><i class="fa fa-globe"></i></a>
                <a class="admin-btn admin-btn-primary" href="/admin-blog/add-post.php"><i class="fa fa-plus"></i> New Post</a>
            </div>
        </header>
        <main class="admin-main"><div class="admin-container">
            <?php if ($flash): ?><div class="admin-alert admin-alert-<?= e($flash['type']) ?>"><i class="fa fa-check-circle"></i><span><?= e($flash['message']) ?></span></div><?php endif; ?>
