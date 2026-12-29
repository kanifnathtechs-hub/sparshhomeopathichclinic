<?php
declare(strict_types=1);

require_once __DIR__ . '/../config/database.php';

function e(?string $value): string
{
    return htmlspecialchars((string) $value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function blog_base_url(): string
{
    $configured = rtrim((string) (getenv('BLOG_BASE_URL') ?: 'https://sparshhomeopathic.com'), '/');
    if ($configured !== '') {
        return $configured;
    }
    $https = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off');
    $host = preg_replace('/[^a-z0-9.\-:\[\]]/i', '', (string) ($_SERVER['HTTP_HOST'] ?? 'localhost')) ?: 'localhost';
    $applicationRoot = realpath(__DIR__ . '/..');
    $path = '';

    // Prefer the web-server request path. This prevents a filesystem path such
    // as /Applications/XAMPP/... from ever being exposed as a browser URL.
    $scriptName = str_replace('\\', '/', (string) ($_SERVER['SCRIPT_NAME'] ?? ''));
    $rootName = $applicationRoot ? basename($applicationRoot) : '';
    if ($scriptName !== '' && $rootName !== '' && preg_match('#^(.*?/' . preg_quote($rootName, '#') . ')(?:/|$)#', $scriptName, $match)) {
        $path = $match[1];
    }

    $documentRoot = realpath((string) ($_SERVER['DOCUMENT_ROOT'] ?? ''));
    if ($path === '' && $documentRoot && $applicationRoot && str_starts_with($applicationRoot, $documentRoot)) {
        $path = str_replace(DIRECTORY_SEPARATOR, '/', substr($applicationRoot, strlen($documentRoot)));
    }
    return ($https ? 'https' : 'http') . '://' . $host . rtrim($path, '/');
}

function blog_url(string $path = ''): string
{
    return blog_base_url() . '/' . ltrim($path, '/');
}

function slugify(string $value): string
{
    $value = trim(mb_strtolower($value, 'UTF-8'));
    if (function_exists('transliterator_transliterate')) {
        $value = transliterator_transliterate('Any-Latin; Latin-ASCII', $value);
    }
    $value = preg_replace('/[^a-z0-9]+/i', '-', $value) ?? '';
    return trim($value, '-') ?: 'post';
}

function unique_slug(PDO $pdo, string $value, ?int $ignoreId = null): string
{
    $base = slugify($value);
    $slug = $base;
    $suffix = 2;
    do {
        $sql = 'SELECT COUNT(*) FROM blog_posts WHERE slug = ?' . ($ignoreId ? ' AND id <> ?' : '');
        $stmt = $pdo->prepare($sql);
        $stmt->execute($ignoreId ? [$slug, $ignoreId] : [$slug]);
        if ((int) $stmt->fetchColumn() === 0) {
            return $slug;
        }
        $slug = $base . '-' . $suffix++;
    } while (true);
}

function post_url(array $post): string
{
    return blog_url('blog/' . rawurlencode((string) $post['slug']));
}

function category_url(array $category): string
{
    $slug = $category['category_slug'] ?? $category['slug'] ?? '';
    return blog_url('blog/category/' . rawurlencode((string) $slug));
}

function image_url(?string $path): string
{
    $path = trim((string) $path);
    if ($path === '') {
        return blog_url('assets/img/post1.jpg');
    }
    if (preg_match('#^https?://#i', $path)) {
        return $path;
    }
    return blog_url(ltrim($path, '/'));
}

function excerpt(string $text, int $length = 165): string
{
    $text = trim(preg_replace('/\s+/', ' ', strip_tags($text)) ?? '');
    return mb_strlen($text) <= $length ? $text : rtrim(mb_substr($text, 0, $length - 1)) . '…';
}

function safe_post_html(string $html): string
{
    $html = strip_tags($html, '<p><br><h2><h3><h4><ul><ol><li><strong><em><blockquote>');
    return preg_replace_callback(
        '/<(\/?)(p|br|h2|h3|h4|ul|ol|li|strong|em|blockquote)\b[^>]*>/i',
        static fn(array $match): string => '<' . $match[1] . strtolower($match[2]) . '>',
        $html
    ) ?? '';
}

function render_post_content(string $content): string
{
    $html = safe_post_html($content);
    return preg_replace_callback(
        '/\{\{image:(admin-blog\/uploads\/[a-f0-9]{32}\.(?:jpg|png|webp))\|([^}]*)\}\}/i',
        static function (array $match): string {
            $alt = trim($match[2]) !== '' ? trim($match[2]) : 'Sparsh Homoeopathic Clinic article';
            return '<img class="dynamic-inline-image" src="' . e(image_url($match[1])) . '" alt="' . e($alt) . '" loading="lazy">';
        },
        $html
    ) ?? $html;
}

function csrf_token(): string
{
    if (session_status() !== PHP_SESSION_ACTIVE) {
        session_start();
    }
    if (empty($_SESSION['csrf_token'])) {
        $_SESSION['csrf_token'] = bin2hex(random_bytes(32));
    }
    return (string) $_SESSION['csrf_token'];
}

function verify_csrf(): void
{
    $token = $_POST['csrf_token'] ?? '';
    if (!is_string($token) || !hash_equals(csrf_token(), $token)) {
        http_response_code(403);
        exit('Invalid or expired form token. Please go back and try again.');
    }
}

function flash(string $type, string $message): void
{
    $_SESSION['flash'] = ['type' => $type, 'message' => $message];
}

function consume_flash(): ?array
{
    $flash = $_SESSION['flash'] ?? null;
    unset($_SESSION['flash']);
    return is_array($flash) ? $flash : null;
}

function get_categories(PDO $pdo, bool $withCounts = false): array
{
    $sql = $withCounts
        ? "SELECT c.*, COUNT(p.id) post_count FROM blog_categories c LEFT JOIN blog_posts p ON p.category_id=c.id AND p.status='published' AND p.published_at<=NOW() GROUP BY c.id ORDER BY c.name"
        : 'SELECT * FROM blog_categories ORDER BY name';
    return $pdo->query($sql)->fetchAll();
}

function get_tags(PDO $pdo): array
{
    return $pdo->query('SELECT * FROM blog_tags ORDER BY name')->fetchAll();
}

function published_condition(string $alias = 'p'): string
{
    return "{$alias}.status = 'published' AND {$alias}.published_at IS NOT NULL AND {$alias}.published_at <= NOW()";
}

function get_recent_posts(PDO $pdo, int $limit = 4, ?int $exclude = null): array
{
    $sql = 'SELECT p.*, c.name category_name, c.slug category_slug FROM blog_posts p LEFT JOIN blog_categories c ON c.id=p.category_id WHERE ' . published_condition();
    $params = [];
    if ($exclude) {
        $sql .= ' AND p.id <> ?';
        $params[] = $exclude;
    }
    $sql .= ' ORDER BY p.published_at DESC, p.id DESC LIMIT ' . max(1, min(12, $limit));
    $stmt = $pdo->prepare($sql);
    $stmt->execute($params);
    return $stmt->fetchAll();
}

function upload_featured_image(array $file, ?string $current = null): ?string
{
    if (($file['error'] ?? UPLOAD_ERR_NO_FILE) === UPLOAD_ERR_NO_FILE) {
        return $current;
    }
    if (($file['error'] ?? UPLOAD_ERR_OK) !== UPLOAD_ERR_OK || ($file['size'] ?? 0) > 5 * 1024 * 1024) {
        throw new RuntimeException('Image upload failed or exceeds the 5 MB limit.');
    }
    $finfo = new finfo(FILEINFO_MIME_TYPE);
    $mime = $finfo->file((string) $file['tmp_name']);
    $extensions = ['image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp'];
    if (!isset($extensions[$mime])) {
        throw new RuntimeException('Only JPG, PNG, and WebP images are allowed.');
    }
    if (@getimagesize((string) $file['tmp_name']) === false) {
        throw new RuntimeException('The uploaded file is not a valid image.');
    }
    $directory = __DIR__ . '/../admin-blog/uploads';
    if (!is_dir($directory) && !mkdir($directory, 0755, true) && !is_dir($directory)) {
        throw new RuntimeException('Upload directory is not writable.');
    }
    $filename = bin2hex(random_bytes(16)) . '.' . $extensions[$mime];
    if (!move_uploaded_file((string) $file['tmp_name'], $directory . '/' . $filename)) {
        throw new RuntimeException('Unable to save the uploaded image.');
    }
    return 'admin-blog/uploads/' . $filename;
}

function delete_uploaded_image(?string $path): void
{
    if (!$path || !preg_match('#^admin-blog/uploads/[a-f0-9]{32}\.(?:jpg|png|webp)$#i', $path)) {
        return;
    }
    $file = dirname(__DIR__) . '/' . $path;
    if (is_file($file)) {
        unlink($file);
    }
}
