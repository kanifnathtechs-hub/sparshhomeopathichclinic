import os
import re

# Read the template file to get header and footer
template_path = '/Applications/XAMPP/xamppfiles/htdocs/sparsh/allergy-doctor-magarpatta-pune.html'
with open(template_path, 'r', encoding='utf-8') as f:
    html = f.read()

# We need to extract the parts before <div id="smooth-wrapper"> and after the footer starts
parts = html.split('<div id="smooth-wrapper">')
header = parts[0]
footer_part = parts[1].split('<!-- Footer Section Start -->')[1]

# Now we construct the new page
new_html = f"""{header}<div id="smooth-wrapper">
            <div id="smooth-content">

                <!-- Breadcrumb Section Start -->
                <div class="breadcrumb-wrapper hero-ptb image-distortion p-relative z-index-1 bg-cover"
                    style="background-color: var(--theme);">
                    <div class="container">
                        <div class="page-heading">
                            <div class="breadcrumb-sub-title">
                                <h1 class="text-white split-title">Expert Diabetes Clinic in Hadapsar, Pune</h1>
                            </div>
                            <ul class="breadcrumb-items wow fadeInUp" data-wow-delay=".5s">
                                <li>
                                    <a href="https://www.sparshhomeopathic.com/">
                                        <i class="fa-solid fa-house"></i> Home
                                    </a>
                                </li>
                                <li>
                                    /
                                </li>
                                <li>
                                    Expert Diabetes Clinic in Hadapsar, Pune
                                </li>
                            </ul>
                        </div>
                    </div>
                </div>

                <!-- Service Details Section 1 Start -->
                <section class="service-details-section-1 section-padding">
                    <div class="container">
                        <div class="row g-4 align-items-center">
                            <div class="col-lg-6">
                                <div class="service-details-image wow fadeInUp" data-wow-delay=".3s">
                                    <img src="assets/img/expert-diabetes-clinic-in-hadapsar-pune.png" alt="Expert Diabetes Clinic in Hadapsar, Pune" class="img-fluid rounded-4 shadow-sm" style="width: 100%; height: auto; object-fit: cover;">
                                </div>
                            </div>
                            <div class="col-lg-6">
                                <div class="service-details-content wow fadeInUp" data-wow-delay=".5s">
                                    <div class="section-title mb-3">
                                        <span class="sub-title tz-sub-tilte tz-sub-anim tx-subTitle">
                                            <img src="assets/img/star.png" alt="img"> Specialized Care
                                        </span>
                                        <h2>Expert Diabetes Clinic in Hadapsar, Pune | Sparsh Homoeopathic Clinic & Polyclinic</h2>
                                    </div>
                                    <p class="text mb-3">
                                        Diabetes can sometimes be too much to handle for people, and when there are a lot of medications but no solutions, it can become even more distressing. This is something that our experts at Sparsh Homoeopathic Clinic & Polyclinic understand well. We provide personalized, holistic, and natural homeopathic care to help manage your condition.
                                    </p>
                                    <p class="text mb-3">
                                        Our doctors are highly experienced in treating diabetes, hypertension, and neurological disorders together, giving you comprehensive care that addresses root causes without side effects.
                                    </p>
                                    <div class="mt-4">
                                        <a class="theme-btn-main style-2" href="appointment.html">
                                            <span class="theme-btn-arrow-left"> <i class="fa-solid fa-arrow-up-right"></i> </span>
                                            <span class="theme-btn">Book Consultation</span>
                                            <span class="theme-btn-arrow-right"> <i class="fa-solid fa-arrow-up-right"></i> </span>
                                        </a>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </section>
                <!-- Service Details Section 1 End -->

                <!-- Service Details Section 2 Start -->
                <section class="service-details-section-2 section-padding pt-0">
                    <div class="container">
                        <div class="row g-4 align-items-center">
                            <div class="col-lg-6 order-2 order-lg-1">
                                <div class="service-details-content wow fadeInUp" data-wow-delay=".3s">
                                    <div class="section-title mb-3">
                                        <span class="sub-title tz-sub-tilte tz-sub-anim tx-subTitle">
                                            <img src="assets/img/star.png" alt="img"> About Our Approach
                                        </span>
                                        <h2>Holistic Diabetes Management at Sparsh Homoeopathic Clinic</h2>
                                    </div>
                                    <p class="text mb-3">
                                        Rather than simply suppressing your blood sugar levels with chemical medications, homeopathy seeks to correct the metabolic imbalance in your body. Our approach involves understanding your complete physical, mental, and genetic profile.
                                    </p>
                                    <p class="text mb-3">
                                        We recognize that conditions like hypertension and nerve weakness often accompany diabetes. Therefore, our treatment plans are designed to strengthen your pancreas, manage blood pressure, and improve overall nerve function concurrently.
                                    </p>
                                    <p class="text mb-3">
                                        Dr. Kavita Bhapkar brings years of clinical expertise to help patients effectively integrate lifestyle changes with safe homeopathic remedies. Many of our patients have successfully adjusted their dosages of conventional medications and transitioned smoothly to our natural treatments under expert supervision.
                                    </p>
                                </div>
                            </div>
                            <div class="col-lg-6 order-1 order-lg-2">
                                <div class="service-details-image wow fadeInUp" data-wow-delay=".5s">
                                    <img src="assets/img/about-expert-diabetes-clinic-hadapsar.png" alt="About Expert Diabetes Care" class="img-fluid rounded-4 shadow-sm" style="width: 100%; height: auto; object-fit: cover;">
                                </div>
                            </div>
                        </div>
                    </div>
                </section>
                <!-- Service Details Section 2 End -->

                <!-- Service Details Section 3 Start -->
                <section class="service-details-section-3 section-padding pt-0">
                    <div class="container">
                        <div class="row justify-content-center">
                            <div class="col-lg-10">
                                <div class="service-details-content wow fadeInUp" data-wow-delay=".3s">
                                    
                                    <!-- Why Choose Us Section -->
                                    <div class="mb-5">
                                        <div class="section-title mb-4">
                                            <span class="sub-title tz-sub-tilte tz-sub-anim tx-subTitle">
                                                <img src="assets/img/star.png" alt="img"> Why Choose Us
                                            </span>
                                            <h2>Why Choose Sparsh For Diabetes & Hypertension</h2>
                                        </div>
                                        <ul class="list-unstyled mt-3 ps-2">
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-circle-check text-success mt-1"></i>
                                                <div>
                                                    <strong>Expert Care in Hadapsar:</strong>
                                                    <span>We are located conveniently in Hadapsar, providing top-tier homeopathic care for patients locally without the need for extensive travel.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-circle-check text-success mt-1"></i>
                                                <div>
                                                    <strong>Comprehensive Condition Management:</strong>
                                                    <span>Our doctors are experienced in managing overlapping health issues such as diabetes, hypertension, and neurological disorders together.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-circle-check text-success mt-1"></i>
                                                <div>
                                                    <strong>Safe Medication Adjustment:</strong>
                                                    <span>We assist you in safely adjusting your current medication dosages and switching to natural homeopathy under strict medical supervision.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-circle-check text-success mt-1"></i>
                                                <div>
                                                    <strong>Root-Cause Focus:</strong>
                                                    <span>Our treatments go beyond symptom suppression to promote deep healing, metabolic restoration, and long-term wellness.</span>
                                                </div>
                                            </li>
                                        </ul>
                                    </div>

                                    <!-- FAQ Section -->
                                    <div class="mb-5">
                                        <div class="section-title mb-4">
                                            <span class="sub-title tz-sub-tilte tz-sub-anim tx-subTitle">
                                                <img src="assets/img/star.png" alt="img"> FAQ
                                            </span>
                                            <h2>Frequently Asked Questions</h2>
                                        </div>
                                        <div class="accordion mt-4" id="faqAccordion">
                                            
                                            <!-- FAQ 1 -->
                                            <div class="accordion-item mb-3 border-0 shadow-sm rounded-3">
                                                <h2 class="accordion-header" id="headingOne">
                                                    <button class="accordion-button collapsed rounded-3 fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseOne" aria-expanded="false" aria-controls="collapseOne">
                                                        Can I use my current drugs for diabetes with homeopathy?
                                                    </button>
                                                </h2>
                                                <div id="collapseOne" class="accordion-collapse collapse" aria-labelledby="headingOne" data-bs-parent="#faqAccordion">
                                                    <div class="accordion-body text-muted">
                                                        Yes, we can help you to adjust dosages of your current medications and switch to homeopathy safely. Homeopathic medicines can often be taken alongside conventional treatments initially to prevent sudden spikes in blood sugar.
                                                    </div>
                                                </div>
                                            </div>

                                            <!-- FAQ 2 -->
                                            <div class="accordion-item mb-3 border-0 shadow-sm rounded-3">
                                                <h2 class="accordion-header" id="headingTwo">
                                                    <button class="accordion-button collapsed rounded-3 fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseTwo" aria-expanded="false" aria-controls="collapseTwo">
                                                        Do you also treat hypertension and neurological issues at the same clinic?
                                                    </button>
                                                </h2>
                                                <div id="collapseTwo" class="accordion-collapse collapse" aria-labelledby="headingTwo" data-bs-parent="#faqAccordion">
                                                    <div class="accordion-body text-muted">
                                                        Absolutely. Since diabetes, hypertension, and neurological health frequently overlap, our doctors are experienced in managing all three together for more coordinated and effective care.
                                                    </div>
                                                </div>
                                            </div>

                                            <!-- FAQ 3 -->
                                            <div class="accordion-item mb-3 border-0 shadow-sm rounded-3">
                                                <h2 class="accordion-header" id="headingThree">
                                                    <button class="accordion-button collapsed rounded-3 fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseThree" aria-expanded="false" aria-controls="collapseThree">
                                                        How do I book an appointment at Sparsh Homoeopathic Clinic & Polyclinic?
                                                    </button>
                                                </h2>
                                                <div id="collapseThree" class="accordion-collapse collapse" aria-labelledby="headingThree" data-bs-parent="#faqAccordion">
                                                    <div class="accordion-body text-muted">
                                                        You can call our clinic directly or reach out through our website to schedule a visit. Our team will help you find a suitable time and guide you through what to bring for your first consultation.
                                                    </div>
                                                </div>
                                            </div>
                                            
                                        </div>
                                    </div>

                                </div>
                            </div>
                        </div>
                    </div>
                </section>
                <!-- Service Details Section 3 End -->

                <!-- Footer Section Start -->
{footer_part}"""

# Update SEO tags in the header
seo_block = '''<title>Expert Diabetes Clinic in Hadapsar, Pune | Sparsh Homoeopathic Clinic & Polyclinic</title>
    <meta name="description" content="Looking for an expert diabetes clinic in Hadapsar, Pune? Sparsh Homoeopathic Clinic & Polyclinic offers personalized, natural care for diabetes, hypertension, and neurological conditions. Book your consultation today." />
    <link rel="canonical" href="https://www.sparshhomeopathic.com/expert-diabetes-clinic-in-hadapsar-pune/" />
    <meta name="robots" content="index, follow" />
    <!-- JSON-LD Schema Markup -->
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "MedicalClinic",
      "@id": "https://www.sparshhomeopathic.com/expert-diabetes-clinic-in-hadapsar-pune/",
      "name": "Sparsh Homoeopathic Clinic & Polyclinic",
      "url": "https://www.sparshhomeopathic.com/expert-diabetes-clinic-in-hadapsar-pune/",
      "description": "Sparsh Homoeopathic Clinic & Polyclinic is a trusted expert diabetes clinic in Hadapsar, Pune, offering personalized homeopathic treatment for diabetes, hypertension, and neurological disorders.",
      "image": "https://www.sparshhomeopathic.com/images/clinic-front.jpg",
      "telephone": "+91-9359977812",
      "areaServed": [
        { "@type": "City", "name": "Hadapsar" },
        { "@type": "City", "name": "Pune" }
      ],
      "serviceType": [
        "Diabetes Treatment",
        "Hypertension Treatment",
        "Neurological Disorder Treatment",
        "Homeopathic Consultation",
        "Diabetic Complication Management",
        "Thyroid Imbalance Treatment",
        "Blood Pressure Management",
        "Nerve Weakness Treatment",
        "Lifestyle Disorder Treatment",
        "Chronic Disease Management"
      ]
    }
    </script>'''

# Regex replace the old SEO block
# The old one starts at <title> and ends at </script>
new_html = re.sub(r'<title>.*?</script>', seo_block, new_html, flags=re.DOTALL)

with open('/Applications/XAMPP/xamppfiles/htdocs/sparsh/expert-diabetes-clinic-in-hadapsar-pune.html', 'w', encoding='utf-8') as f:
    f.write(new_html)

print("Created expert-diabetes-clinic-in-hadapsar-pune.html")
