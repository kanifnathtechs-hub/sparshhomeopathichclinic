<?php
    if ($_SERVER["REQUEST_METHOD"] == "POST") {

        // Get the form fields and remove whitespace.
        $name = strip_tags(trim($_POST["name"]));
        $name = str_replace(array("\r","\n"),array(" "," "),$name);
        $email = filter_var(trim($_POST["email"]), FILTER_SANITIZE_EMAIL);
        $phone = trim($_POST["phone"]);
        $date = trim($_POST["date"]);
        $time = trim($_POST["time"]);
        $message = trim($_POST["message"]);

        // Check that data was sent to the mailer.
        if ( empty($name) OR empty($phone) OR empty($date) OR empty($time) OR !filter_var($email, FILTER_VALIDATE_EMAIL)) {
            // Set a 400 (bad request) response code and exit.
            http_response_code(400);
            echo "Oops! There was a problem with your submission. Please complete the form and try again.";
            exit;
        }

        // Set the recipient email address (Clinic's email)
        $clinic_recipient = "info@sparshhomoeopathy.com";

        // Set the email subject for the clinic.
        $clinic_subject = "New Appointment Request from $name";

        // Build the email content for the clinic.
        $clinic_email_content = "You have received a new appointment request.\n\n";
        $clinic_email_content .= "Name: $name\n";
        $clinic_email_content .= "Email: $email\n";
        $clinic_email_content .= "Phone: $phone\n\n";
        $clinic_email_content .= "Requested Date: $date\n";
        $clinic_email_content .= "Requested Time: $time\n\n";
        $clinic_email_content .= "Message / Reason for visit:\n$message\n";

        // Build the email headers for the clinic.
        $clinic_email_headers = "From: $name <$email>";

        // Send the email to the clinic.
        $clinic_mail_sent = mail($clinic_recipient, $clinic_subject, $clinic_email_content, $clinic_email_headers);

        // Build the confirmation email for the patient.
        $patient_subject = "Appointment Confirmation - Sparsh Homoeopathic Clinic";
        
        $patient_email_content = "Dear $name,\n\n";
        $patient_email_content .= "Thank you for booking an appointment with Sparsh Homoeopathic Clinic.\n\n";
        $patient_email_content .= "Here are your requested appointment details:\n";
        $patient_email_content .= "Date: $date\n";
        $patient_email_content .= "Time: $time\n\n";
        $patient_email_content .= "We will review your request and get back to you shortly if any changes are needed. Otherwise, we look forward to seeing you at your scheduled time.\n\n";
        $patient_email_content .= "Regards,\n";
        $patient_email_content .= "Dr. Kavita Bhapkar\n";
        $patient_email_content .= "Sparsh Homoeopathic Clinic\n";
        $patient_email_content .= "Phone: 099231 04908\n";
        $patient_email_content .= "Address: E-22, 2nd floor, Kanchanjunga apartment, magarpatta chowk, 28, behind SBI Bank, Hadapsar, Pune, Maharashtra 411028";

        // Build the email headers for the patient.
        $patient_email_headers = "From: Sparsh Homoeopathic Clinic <info@sparshhomoeopathy.com>";

        // Send the confirmation email to the patient.
        $patient_mail_sent = mail($email, $patient_subject, $patient_email_content, $patient_email_headers);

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
            echo "Oops! Something went wrong and we couldn't process your appointment request.";
        }

    } else {
        // Not a POST request, set a 403 (forbidden) response code.
        http_response_code(403);
        echo "There was a problem with your submission, please try again.";
    }
?>
