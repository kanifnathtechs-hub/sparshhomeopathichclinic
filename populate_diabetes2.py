import os
import re

# Read the template file to get header and footer (we can use the file we just generated as base)
template_path = '/Applications/XAMPP/xamppfiles/htdocs/sparsh/expert-diabetes-clinic-in-hadapsar-pune.html'
with open(template_path, 'r', encoding='utf-8') as f:
    html = f.read()

# Split to get header (up to smooth-wrapper) and footer (after the main content section)
parts = html.split('<div id="smooth-wrapper">')
header = parts[0]
footer_part = parts[1].split('<!-- Footer Section Start -->')[1]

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
                                        Diabetes can sometimes be too much to handle for people, and when there are a lot of medications but no solutions, it can become even more distressing. This is something that our experts at Sparsh Homoeopathic Clinic & Polyclinic empathize with very strongly, which is why people in the whole city rely on us for Expert Diabetes Clinics in Hadapsar, Pune.
                                    </p>
                                    <p class="text mb-3">
                                        While most doctors deal with diabetes through controlling blood sugar levels, we take things further and try to figure out the reasons for your illness, in order to help you attain overall wellness. Whether you are a recent diabetes patient or have been managing it for quite some time, we are there for you with our compassion, science and traditional homoeopathic practices.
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
                                            <img src="assets/img/star.png" alt="img"> About Us
                                        </span>
                                        <h2>About Sparsh Homoeopathic Clinic & Polyclinic, Your Expert Diabetes Clinic in Hadapsar, Pune</h2>
                                    </div>
                                    <p class="text mb-3">
                                        Sparsh Homoeopathic Clinic & Polyclinic rests on the foundation of the idea that the therapy has to be mild, personalized, and should have no unnecessary side effects. Our clinic, situated in the center of Hadapsar, has evolved into a reliable place for families to visit when looking for a truly different path from life-long dependence on regular drugs. We offer our services as an Expert Diabetes Clinic in Hadapsar, Pune, using the basics of homeopathy and the knowledge about the disease and its symptoms to create a proper treatment plan for your specific needs.
                                    </p>
                                    <p class="text mb-3">
                                        For years, we have been treating a great number of people suffering not only from diabetes but also from hypertension and different problems with their nervous system. At Sparsh, doctors make sure to listen to their patients' concerns, understand their health condition by studying their case history, and only then suggest some remedies for them. Such a patient-centric attitude makes our clinic different, which is why so many people prefer referring their relatives and friends to us.
                                    </p>
                                    <p class="text mb-3">
                                        What makes this Expert Diabetes Clinic in Hadapsar, Pune different is the way our doctors stay involved throughout your journey, not just during the first visit. We track your reports over time, celebrate small improvements with you, and adjust the treatment plan whenever your body signals a change. Many of our patients come to us after years of frustration with generic prescriptions, and it is deeply satisfying for our team to help them regain confidence in their own health.
                                    </p>
                                </div>
                            </div>
                            <div class="col-lg-6 order-1 order-lg-2">
                                <div class="service-details-image wow fadeInUp" data-wow-delay=".5s">
                                    <img src="assets/img/about-expert-diabetes-clinic-hadapsar.png" alt="About Sparsh Homoeopathic Clinic" class="img-fluid rounded-4 shadow-sm" style="width: 100%; height: auto; object-fit: cover;">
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
                                                <img src="assets/img/star.png" alt="img"> Patient Choice
                                            </span>
                                            <h2>Why Choose Our Expert Diabetes Clinic in Hadapsar, Pune</h2>
                                        </div>
                                        <ul class="list-unstyled mt-3 ps-2">
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-circle-check text-success mt-1"></i>
                                                <div>
                                                    <strong>Personalized Case Study For Every Patient:</strong>
                                                    <span>Every case of diabetes is unique; thus, our approach to treatment does not involve general prescriptions. Each individual case starts off with an in-depth discussion of your symptoms, medical background, and lifestyle.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-circle-check text-success mt-1"></i>
                                                <div>
                                                    <strong>Professional Homeopathic Specialists:</strong>
                                                    <span>Our doctors have extensive experience dealing with diabetes, hypertension, and neurological conditions, meaning you will get professional advice based on practical experience rather than theory.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-circle-check text-success mt-1"></i>
                                                <div>
                                                    <strong>Treatment Aimed At Root Cause:</strong>
                                                    <span>Instead of covering up the symptoms, we strive to find out the cause of blood sugar instability and solve the issue at its root.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-circle-check text-success mt-1"></i>
                                                <div>
                                                    <strong>Natural Medicines With No Side Effects:</strong>
                                                    <span>Homeopathic medications are made of natural ingredients, which allows them to be used for extended periods of time without causing harm to the body.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-circle-check text-success mt-1"></i>
                                                <div>
                                                    <strong>Open Dialogue:</strong>
                                                    <span>We provide explanations of your treatment plan in understandable terms. Being centrally located, our clinic is easily accessible for patients across Hadapsar, Magarpatta, and nearby areas of Pune.</span>
                                                </div>
                                            </li>
                                        </ul>
                                    </div>

                                    <!-- Our Approach Section -->
                                    <div class="mb-5">
                                        <div class="section-title mb-4">
                                            <span class="sub-title tz-sub-tilte tz-sub-anim tx-subTitle">
                                                <img src="assets/img/star.png" alt="img"> Methodology
                                            </span>
                                            <h2>Our Approach to the Treatment of Diabetics at Our Expert Diabetes Clinic in Hadapsar, Pune</h2>
                                        </div>
                                        <p class="text mb-3">
                                            Each one of our patients undergoes an evaluation process that aims to understand the real issue in its essence. The process starts with analyzing their history, previous reports, the medication they are using, lifestyle habits, and the amount of stress. Then we choose for you a particular remedy that corresponds with your constitution.
                                        </p>
                                        <p class="text mb-3">
                                            Moreover, we know that the proper diet and daily activities help a lot in coping with such problems as diabetes, high blood pressure, and nervous system conditions. For this reason, our consultations sometimes involve useful recommendations related to eating habits, physical activity, sleep, as well as the medications you receive.
                                        </p>
                                        <p class="text mb-3">
                                            Patients frequently tell us that visiting an Expert Diabetes Clinic in Hadapsar, Pune changed the way they think about their own health. Instead of feeling like a passive recipient of prescriptions, they become active participants in their recovery, asking questions and understanding the reasoning behind each recommendation. This sense of partnership between doctor and patient is something we value deeply and try to nurture in every consultation.
                                        </p>
                                    </div>

                                    <!-- Conditions Treated Section -->
                                    <div class="mb-5">
                                        <div class="section-title mb-4">
                                            <span class="sub-title tz-sub-tilte tz-sub-anim tx-subTitle">
                                                <img src="assets/img/star.png" alt="img"> Medical Focus
                                            </span>
                                            <h2>Conditions We Treat at Sparsh Homoeopathic Clinic & Polyclinic</h2>
                                        </div>
                                        <p class="text mb-3">
                                            While diabetes management remains one of our core specialties, our doctors are equally skilled in treating a wide range of related conditions, including:
                                        </p>
                                        <ul class="list-unstyled mt-3 ps-2">
                                            <li class="mb-2 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-disease text-success mt-1"></i>
                                                <span>Type 1 and Type 2 diabetes</span>
                                            </li>
                                            <li class="mb-2 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-disease text-success mt-1"></i>
                                                <span>Hypertension and blood pressure irregularities</span>
                                            </li>
                                            <li class="mb-2 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-disease text-success mt-1"></i>
                                                <span>Neurological concerns such as nerve weakness and tingling sensations</span>
                                            </li>
                                            <li class="mb-2 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-disease text-success mt-1"></i>
                                                <span>Diabetic complications affecting kidneys, eyes, and skin</span>
                                            </li>
                                            <li class="mb-2 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-disease text-success mt-1"></i>
                                                <span>Thyroid imbalances often linked with diabetes</span>
                                            </li>
                                            <li class="mb-2 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-disease text-success mt-1"></i>
                                                <span>Stress-related and lifestyle disorders</span>
                                            </li>
                                        </ul>
                                        <p class="text mt-3">
                                            Because diabetes, hypertension, and neurological health are often interconnected, treating them together under one experienced team can lead to far better outcomes than managing each in isolation. This is one of the reasons families choose us as their long-term Expert Diabetes Clinic in Hadapsar, Pune, since they can address multiple related concerns without having to visit several different specialists across the city.
                                        </p>
                                    </div>

                                    <!-- Benefits Section -->
                                    <div class="mb-5">
                                        <div class="section-title mb-4">
                                            <span class="sub-title tz-sub-tilte tz-sub-anim tx-subTitle">
                                                <img src="assets/img/star.png" alt="img"> Advantages
                                            </span>
                                            <h2>Benefits of Choosing Homeopathic Treatment at Our Expert Diabetes Clinic in Hadapsar, Pune</h2>
                                        </div>
                                        <ul class="list-unstyled mt-3 ps-2">
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-shield-halved text-success mt-1"></i>
                                                <div>
                                                    <strong>Gentle on the Body:</strong>
                                                    <span>Natural remedies work with your system rather than forcing rapid changes that can strain your organs.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-shield-halved text-success mt-1"></i>
                                                <div>
                                                    <strong>No Harmful Side Effects:</strong>
                                                    <span>Unlike some conventional drugs, properly prescribed homeopathic medicines rarely cause unwanted reactions.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-shield-halved text-success mt-1"></i>
                                                <div>
                                                    <strong>Addresses the Whole Person:</strong>
                                                    <span>Treatment considers your physical, mental, and emotional health together, not just isolated symptoms.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-shield-halved text-success mt-1"></i>
                                                <div>
                                                    <strong>Supports Long-Term Wellness:</strong>
                                                    <span>Patients often report improved energy, better sleep, and reduced dependency on multiple medications over time.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-shield-halved text-success mt-1"></i>
                                                <div>
                                                    <strong>Cost-Effective Care:</strong>
                                                    <span>Homeopathic consultations and remedies are generally more affordable than extensive long-term drug regimens.</span>
                                                </div>
                                            </li>
                                            <li class="mb-3 d-flex align-items-start gap-2">
                                                <i class="fa-solid fa-shield-halved text-success mt-1"></i>
                                                <div>
                                                    <strong>Suitable for All Age Groups:</strong>
                                                    <span>From young adults to senior citizens, our treatments are adapted safely for every stage of life.</span>
                                                </div>
                                            </li>
                                        </ul>
                                    </div>

                                    <!-- Our Commitment Section -->
                                    <div class="mb-5">
                                        <div class="section-title mb-4">
                                            <span class="sub-title tz-sub-tilte tz-sub-anim tx-subTitle">
                                                <img src="assets/img/star.png" alt="img"> Trust
                                            </span>
                                            <h2>Our Commitment to Being Your Reliable Expert Diabetes Clinic in Hadapsar, Pune</h2>
                                        </div>
                                        <p class="text mb-3">
                                            In Sparsh Homoeopathic Clinic & Polyclinic, you can rest assured we will guide you honestly rather than trying to rush you through with promises. We will never inflate our success or pressure you into any unnecessary treatment but only be there to support you throughout each step of your journey to wellness.
                                        </p>
                                        <p class="text mb-3">
                                            We have earned our reputation as a reliable Expert Diabetes Clinic in Hadapsar, Pune through one satisfied patient at a time. We also commit to continuous research and updating ourselves with the current knowledge regarding diabetes, hypertension, and neurology in homeopathy. Your trust is important to us and every recommendation we give to you is based on what is truly best for your health.
                                        </p>
                                    </div>
                                    
                                    <!-- Booking CTA -->
                                    <div class="mb-5">
                                        <div class="section-title mb-4">
                                            <span class="sub-title tz-sub-tilte tz-sub-anim tx-subTitle">
                                                <img src="assets/img/star.png" alt="img"> Get in Touch
                                            </span>
                                            <h2>Book Your Consultation with Our Expert Diabetes Clinic in Hadapsar, Pune</h2>
                                        </div>
                                        <p class="text mb-3">
                                            Taking the first step toward better health does not have to be complicated. Reach out to our team today to schedule a consultation and discover how our approach to diabetes, hypertension, and neurological care can make a real difference in your daily life. Our friendly staff will help you find a convenient appointment time and answer any questions you may have before your visit.
                                        </p>
                                        <div class="mt-4">
                                            <a class="theme-btn-main style-2" href="contact.html">
                                                <span class="theme-btn-arrow-left"> <i class="fa-solid fa-arrow-up-right"></i> </span>
                                                <span class="theme-btn">Contact Us</span>
                                                <span class="theme-btn-arrow-right"> <i class="fa-solid fa-arrow-up-right"></i> </span>
                                            </a>
                                        </div>
                                    </div>

                                    <!-- FAQ Section -->
                                    <div class="mb-5">
                                        <div class="section-title mb-4">
                                            <span class="sub-title tz-sub-tilte tz-sub-anim tx-subTitle">
                                                <img src="assets/img/star.png" alt="img"> FAQ
                                            </span>
                                            <h2>Frequently Asked Questions About Our Expert Diabetes Clinic in Hadapsar, Pune</h2>
                                        </div>
                                        <div class="accordion mt-4" id="faqAccordion">
                                            
                                            <!-- FAQ 1 -->
                                            <div class="accordion-item mb-3 border-0 shadow-sm rounded-3">
                                                <h2 class="accordion-header" id="headingOne">
                                                    <button class="accordion-button collapsed rounded-3 fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseOne" aria-expanded="false" aria-controls="collapseOne">
                                                        Does homeopathic treatment work for diabetes management?
                                                    </button>
                                                </h2>
                                                <div id="collapseOne" class="accordion-collapse collapse" aria-labelledby="headingOne" data-bs-parent="#faqAccordion">
                                                    <div class="accordion-body text-muted">
                                                        It works well for most people in the context of stabilizing blood glucose levels and gaining more energy by combining homeopathy and proper nutrition.
                                                    </div>
                                                </div>
                                            </div>

                                            <!-- FAQ 2 -->
                                            <div class="accordion-item mb-3 border-0 shadow-sm rounded-3">
                                                <h2 class="accordion-header" id="headingTwo">
                                                    <button class="accordion-button collapsed rounded-3 fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseTwo" aria-expanded="false" aria-controls="collapseTwo">
                                                        How soon do I expect to see some effect in your clinic?
                                                    </button>
                                                </h2>
                                                <div id="collapseTwo" class="accordion-collapse collapse" aria-labelledby="headingTwo" data-bs-parent="#faqAccordion">
                                                    <div class="accordion-body text-muted">
                                                        It varies depending on the severity of your condition and how long you have suffered from it. Some people start noticing positive changes in just a couple of weeks, while other chronic patients need several months to get the effect.
                                                    </div>
                                                </div>
                                            </div>

                                            <!-- FAQ 3 -->
                                            <div class="accordion-item mb-3 border-0 shadow-sm rounded-3">
                                                <h2 class="accordion-header" id="headingThree">
                                                    <button class="accordion-button collapsed rounded-3 fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseThree" aria-expanded="false" aria-controls="collapseThree">
                                                        Can I use my current drugs for diabetes with homeopathy?
                                                    </button>
                                                </h2>
                                                <div id="collapseThree" class="accordion-collapse collapse" aria-labelledby="headingThree" data-bs-parent="#faqAccordion">
                                                    <div class="accordion-body text-muted">
                                                        Yes, we can help you to adjust dosages of your current medications and switch to homeopathy safely.
                                                    </div>
                                                </div>
                                            </div>

                                            <!-- FAQ 4 -->
                                            <div class="accordion-item mb-3 border-0 shadow-sm rounded-3">
                                                <h2 class="accordion-header" id="headingFour">
                                                    <button class="accordion-button collapsed rounded-3 fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFour" aria-expanded="false" aria-controls="collapseFour">
                                                        Do you also treat hypertension and neurological issues at the same clinic?
                                                    </button>
                                                </h2>
                                                <div id="collapseFour" class="accordion-collapse collapse" aria-labelledby="headingFour" data-bs-parent="#faqAccordion">
                                                    <div class="accordion-body text-muted">
                                                        Absolutely. Since diabetes, hypertension, and neurological health frequently overlap, our doctors are experienced in managing all three together for more coordinated and effective care.
                                                    </div>
                                                </div>
                                            </div>

                                            <!-- FAQ 5 -->
                                            <div class="accordion-item mb-3 border-0 shadow-sm rounded-3">
                                                <h2 class="accordion-header" id="headingFive">
                                                    <button class="accordion-button collapsed rounded-3 fw-bold" type="button" data-bs-toggle="collapse" data-bs-target="#collapseFive" aria-expanded="false" aria-controls="collapseFive">
                                                        How do I book an appointment at Sparsh Homoeopathic Clinic & Polyclinic?
                                                    </button>
                                                </h2>
                                                <div id="collapseFive" class="accordion-collapse collapse" aria-labelledby="headingFive" data-bs-parent="#faqAccordion">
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

with open('/Applications/XAMPP/xamppfiles/htdocs/sparsh/expert-diabetes-clinic-in-hadapsar-pune.html', 'w', encoding='utf-8') as f:
    f.write(new_html)

print("Created expert-diabetes-clinic-in-hadapsar-pune.html successfully!")
