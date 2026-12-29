<?php
declare(strict_types=1);
require_once __DIR__ . '/../includes/auth-check.php';
$pdo = db();
$error = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    verify_csrf();
    $currentPassword = (string) ($_POST['current_password'] ?? '');
    $newPassword = (string) ($_POST['new_password'] ?? '');
    $confirmPassword = (string) ($_POST['confirm_password'] ?? '');
    $stmt = $pdo->prepare('SELECT password_hash FROM admins WHERE id = ? AND status = ? LIMIT 1');
    $stmt->execute([(int) $_SESSION['admin_id'], 'active']);
    $passwordHash = $stmt->fetchColumn();
    if (!is_string($passwordHash) || !password_verify($currentPassword, $passwordHash)) {
        $error = 'Your current password is incorrect.';
    } elseif (strlen($newPassword) < 10) {
        $error = 'The new password must contain at least 10 characters.';
    } elseif (!preg_match('/[A-Z]/', $newPassword) || !preg_match('/[a-z]/', $newPassword) || !preg_match('/\d/', $newPassword)) {
        $error = 'Use at least one uppercase letter, one lowercase letter, and one number.';
    } elseif ($newPassword !== $confirmPassword) {
        $error = 'The new password and confirmation do not match.';
    } elseif (password_verify($newPassword, $passwordHash)) {
        $error = 'Your new password must be different from your current password.';
    } else {
        $update = $pdo->prepare('UPDATE admins SET password_hash = ? WHERE id = ?');
        $update->execute([password_hash($newPassword, PASSWORD_DEFAULT), (int) $_SESSION['admin_id']]);
        session_regenerate_id(true);
        flash('success', 'Your password was changed successfully.');
        header('Location: /admin-blog/change-password.php');
        exit;
    }
}
$adminTitle = 'Change Password';
require __DIR__ . '/_header.php';
?>
<div class="admin-account-layout">
    <section class="admin-card admin-password-card">
        <div class="admin-heading"><div><span class="admin-eyebrow">Account security</span><h1>Change Password</h1><p>Update the password used to access Blog Studio.</p></div><span class="admin-security-icon"><i class="fa fa-shield"></i></span></div>
        <?php if ($error): ?><div class="admin-alert admin-alert-danger"><i class="fa fa-exclamation-circle"></i><span><?= e($error) ?></span></div><?php endif; ?>
        <form method="post" autocomplete="off">
            <input type="hidden" name="csrf_token" value="<?= e(csrf_token()) ?>">
            <div class="admin-field"><label for="current_password">Current password</label><div class="admin-password-input"><i class="fa fa-lock"></i><input id="current_password" type="password" name="current_password" required autocomplete="current-password" placeholder="Enter your current password"></div></div>
            <div class="admin-field"><label for="new_password">New password</label><div class="admin-password-input"><i class="fa fa-key"></i><input id="new_password" type="password" name="new_password" required autocomplete="new-password" minlength="10" placeholder="Create a strong new password"></div></div>
            <div class="admin-field"><label for="confirm_password">Confirm new password</label><div class="admin-password-input"><i class="fa-solid fa-circle-check"></i><input id="confirm_password" type="password" name="confirm_password" required autocomplete="new-password" minlength="10" placeholder="Repeat your new password"></div></div>
            <div class="admin-password-requirements"><strong>Password requirements</strong><span><i class="fa fa-check"></i> At least 10 characters</span><span><i class="fa fa-check"></i> Uppercase and lowercase letters</span><span><i class="fa fa-check"></i> At least one number</span></div>
            <button class="admin-btn admin-btn-primary" type="submit"><i class="fa fa-save"></i> Update Password</button>
        </form>
    </section>
    <aside class="admin-security-note"><span class="admin-security-note-icon"><i class="fa fa-lock"></i></span><h2>Keep your account secure</h2><p>Use a unique password that you do not use on another website. Never share administrator credentials.</p><ul><li>Change the initial password immediately</li><li>Avoid names and common phrases</li><li>Use a trusted password manager</li></ul></aside>
</div>
<?php require __DIR__ . '/_footer.php'; ?>
