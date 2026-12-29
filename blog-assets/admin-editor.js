(function () {
    'use strict';
    var editor = document.getElementById('content');
    if (!editor) return;

    var label = document.querySelector('label[for="content"]');
    var toolbar = document.createElement('div');
    toolbar.className = 'admin-content-toolbar';
    toolbar.innerHTML = '<span><i class="fa fa-picture-o"></i> Blog body media</span><button type="button" class="admin-inline-image-button"><i class="fa fa-image"></i> Insert Body Image</button>';
    if (label) label.parentNode.insertBefore(toolbar, editor);

    var panel = document.createElement('div');
    panel.className = 'admin-inline-image-panel';
    panel.hidden = true;
    panel.innerHTML = '<div><label for="inline-image-file">Choose image</label><input id="inline-image-file" type="file" accept="image/jpeg,image/png,image/webp"></div><div><label for="inline-image-alt">Image alt text</label><input id="inline-image-alt" type="text" maxlength="180" placeholder="Describe this image"></div><button class="admin-btn admin-btn-primary" id="inline-image-upload" type="button"><i class="fa fa-upload"></i> Upload and Insert</button><span class="admin-inline-image-status" aria-live="polite"></span>';
    editor.insertAdjacentElement('afterend', panel);

    var openButton = toolbar.querySelector('button');
    var uploadButton = panel.querySelector('#inline-image-upload');
    var fileInput = panel.querySelector('#inline-image-file');
    var altInput = panel.querySelector('#inline-image-alt');
    var status = panel.querySelector('.admin-inline-image-status');
    var cursorPosition = 0;

    openButton.addEventListener('click', function () {
        cursorPosition = editor.selectionStart || editor.value.length;
        panel.hidden = !panel.hidden;
        if (!panel.hidden) fileInput.focus();
    });

    uploadButton.addEventListener('click', function () {
        if (!fileInput.files.length) {
            status.textContent = 'Please choose an image.';
            status.className = 'admin-inline-image-status error';
            return;
        }
        var csrf = document.querySelector('input[name="csrf_token"]');
        var data = new FormData();
        data.append('csrf_token', csrf ? csrf.value : '');
        data.append('inline_image', fileInput.files[0]);
        data.append('alt', altInput.value.trim());
        uploadButton.disabled = true;
        status.textContent = 'Uploading…';
        status.className = 'admin-inline-image-status';

        fetch('upload-inline-image.php', {method: 'POST', body: data, credentials: 'same-origin'})
            .then(function (response) { return response.json(); })
            .then(function (result) {
                if (!result.success) throw new Error(result.message || 'Upload failed.');
                var insertion = '\n<p>' + result.token + '</p>\n';
                editor.value = editor.value.slice(0, cursorPosition) + insertion + editor.value.slice(cursorPosition);
                editor.focus();
                editor.selectionStart = editor.selectionEnd = cursorPosition + insertion.length;
                fileInput.value = '';
                altInput.value = '';
                status.textContent = 'Image inserted into the blog body.';
                status.className = 'admin-inline-image-status success';
            })
            .catch(function (error) {
                status.textContent = error.message;
                status.className = 'admin-inline-image-status error';
            })
            .finally(function () { uploadButton.disabled = false; });
    });
}());
