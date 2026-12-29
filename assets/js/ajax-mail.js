 $(function() {

    // Get the forms.
    var forms = $('#contact-form, #appointment-form');

    // Set up an event listener for the forms.
    $(forms).submit(function(e) {
        // Stop the browser from submitting the form.
        e.preventDefault();

        var form = $(this);
        // Get the messages div for this specific form
        var formMessages = form.find('.form-message');
        if (formMessages.length === 0) {
            formMessages = form.next('.form-message');
        }

        // Serialize the form data.
        var formData = form.serialize();

        // Submit the form using AJAX.
        $.ajax({
            type: 'POST',
            url: form.attr('action'),
            data: formData
        })
        .done(function(response) {
            // Make sure that the formMessages div has the 'success' class.
            formMessages.show().removeClass('error').removeClass('alert-danger').addClass('success').addClass('alert alert-success');

            // Set the message text.
            formMessages.html(response);

            // Clear the form.
            form.find('input, textarea, select').val('');
        })
        .fail(function(data) {
            // Make sure that the formMessages div has the 'error' class.
            formMessages.show().removeClass('success').removeClass('alert-success').addClass('error').addClass('alert alert-danger');

            // Set the message text.
            if (data.responseText !== '') {
                formMessages.html(data.responseText);
            } else {
                formMessages.html('Oops! An error occurred and your message could not be sent.');
            }
        });
    });

});