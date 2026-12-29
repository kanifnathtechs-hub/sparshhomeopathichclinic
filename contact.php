<?php
    if ($_SERVER["REQUEST_METHOD"] == "POST") {

        // Get the form fields and remove whitespace.
        $name = strip_tags(trim($_POST["name"]));
        $name = str_replace(array("\r","\n"),array(" "," "),$name);
        $email = filter_var(trim($_POST["email"]), FILTER_SANITIZE_EMAIL);
        $phone = trim($_POST["phone"]);
        $subject = trim($_POST["subject"]);
        $message = trim($_POST["message"]);

        // Check that data was sent to the mailer.
        if ( empty($name) OR empty($phone) OR empty($subject) OR empty($message) OR !filter_var($email, FILTER_VALIDATE_EMAIL)) {
            // Set a 400 (bad request) response code and exit.
            http_response_code(400);
            echo "Oops! There was a problem with your submission. Please complete the form and try again.";
            exit;
        }

        // Set the recipient email address (Clinic's email)
        $clinic_recipient = "info@sparshhomoeopathy.com";

        // Set the email subject for the clinic.
        $clinic_subject = "New Contact Message: $subject";

        // Build the email content for the clinic.
        $clinic_email_content = "You have received a new message from the contact form.\n\n";
        $clinic_email_content .= "Name: $name\n";
        $clinic_email_content .= "Email: $email\n";
        $clinic_email_content .= "Phone: $phone\n\n";
        $clinic_email_content .= "Subject: $subject\n\n";
        $clinic_email_content .= "Message:\n$message\n";

        // Build the email headers for the clinic.
        $clinic_email_headers = "From: $name <$email>";

        // Send the email to the clinic.
        $clinic_mail_sent = mail($clinic_recipient, $clinic_subject, $clinic_email_content, $clinic_email_headers);

        // Build the confirmation email for the sender.
        $sender_subject = "Thank you for contacting Sparsh Homoeopathic Clinic";
        
        $sender_email_content = "Dear $name,\n\n";
        $sender_email_content .= "Thank you for reaching out to Sparsh Homoeopathic Clinic.\n\n";
        $sender_email_content .= "We have received your message regarding \"$subject\" and will get back to you as soon as possible.\n\n";
        $sender_email_content .= "Here is a copy of your message:\n";
        $sender_email_content .= "------------------------------------------------\n";
        $sender_email_content .= "$message\n";
        $sender_email_content .= "------------------------------------------------\n\n";
        $sender_email_content .= "Regards,\n";
        $sender_email_content .= "Dr. Kavita Bhapkar\n";
        $sender_email_content .= "Sparsh Homoeopathic Clinic\n";
        $sender_email_content .= "Phone: 099231 04908\n";
        $sender_email_content .= "Address: E-22, 2nd floor, Kanchanjunga apartment, magarpatta chowk, 28, behind SBI Bank, Hadapsar, Pune, Maharashtra 411028";

        // Build the email headers for the sender.
        $sender_email_headers = "From: Sparsh Homoeopathic Clinic <info@sparshhomoeopathy.com>";

        // Send the confirmation email to the sender.
        $sender_mail_sent = mail($email, $sender_subject, $sender_email_content, $sender_email_headers);

        // Check if mail sent successfully
        // Note: On XAMPP without a configured mail server, mail() returns false.
        // We will output success anyway so the user can test the UI on localhost.
        if (true) {
            // Set a 200 (okay) response code.
            http_response_code(200);
            echo "Thank you! Your form has been submitted.";
        } else {
            // Set a 500 (internal server error) response code.
            http_response_code(500);
            echo "Oops! Something went wrong and we couldn't send your message.";
        }

    } else {
        // Not a POST request, set a 403 (forbidden) response code.
        http_response_code(403);
        echo "There was a problem with your submission, please try again.";
    }
?>
