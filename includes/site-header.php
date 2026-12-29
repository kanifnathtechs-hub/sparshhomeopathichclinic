<?php
header('Cache-Control: no-cache, no-store, must-revalidate');
header('Pragma: no-cache');
$pageTitle = $pageTitle ?? 'Health Blog | Sparsh Homoeopathic Clinic';
$metaDescription = $metaDescription ?? 'Helpful homeopathy and wellness articles from Sparsh Homoeopathic Clinic in Hadapsar, Pune.';
$metaKeywords = $metaKeywords ?? '';
$canonical = $canonical ?? blog_url('blog');
$heading = $heading ?? 'Health Blog';
$breadcrumb = $breadcrumb ?? 'Blog';
$ogTitle = $ogTitle ?? $pageTitle;
$ogDescription = $ogDescription ?? $metaDescription;
$ogImage = $ogImage ?? image_url('assets/img/logo/sparsh-logo.png');
$ogType = $ogType ?? 'website';
$schemaData = $schemaData ?? null;
?>
<!doctype html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title><?=e($pageTitle)?></title><meta name="robots" content="index, follow"><meta name="description" content="<?=e($metaDescription)?>"><?php if($metaKeywords!==''):?><meta name="keywords" content="<?=e($metaKeywords)?>"><?php endif;?><link rel="canonical" href="<?=e($canonical)?>"><meta property="og:type" content="<?=e($ogType)?>"><meta property="og:site_name" content="Sparsh Homoeopathic Clinic"><meta property="og:title" content="<?=e($ogTitle)?>"><meta property="og:description" content="<?=e($ogDescription)?>"><meta property="og:url" content="<?=e($canonical)?>"><meta property="og:image" content="<?=e($ogImage)?>"><meta name="twitter:card" content="summary_large_image"><?php if(is_array($schemaData)):?><script type="application/ld+json"><?=json_encode($schemaData,JSON_UNESCAPED_SLASHES|JSON_UNESCAPED_UNICODE|JSON_HEX_TAG|JSON_HEX_AMP|JSON_HEX_APOS|JSON_HEX_QUOT)?></script><?php endif;?><link rel="shortcut icon" href="<?=e(blog_url('logo.png'))?>"><link rel="stylesheet" href="<?=e(blog_url('assets/css/bootstrap.min.css'))?>"><link rel="stylesheet" href="<?=e(blog_url('assets/css/all.min.css'))?>"><link rel="stylesheet" href="<?=e(blog_url('assets/css/animate.css'))?>"><link rel="stylesheet" href="<?=e(blog_url('assets/css/main.css'))?>"><link rel="stylesheet" href="<?=e(blog_url('assets/css/sparsh-theme.css'))?>"><link rel="stylesheet" href="<?=e(blog_url('blog-assets/blog-dynamic.css?v=20260806-3'))?>"><link rel="stylesheet" href="<?=e(blog_url('blog-assets/inline-images.css'))?>"></head><body><div class="page-wrapper"><button id="back-top" class="back-to-top"><i class="fa-regular fa-arrow-up"></i></button>
<header class="header-section header-1 blog-site-header" id="sticky-header">
    <div class="header-main">
        <nav class="navbar p-0 navbar-expand-xl d-none d-xl-flex">
            <a class="navbar-brand" href="<?=e(blog_url(''))?>">
                <img src="<?=e(blog_url('assets/img/logo/sparsh-logo.png'))?>" alt="Sparsh Homoeopathic Clinic" style="height: 100px; width: auto;">
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse"
                data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent"
                aria-expanded="false" aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarSupportedContent">
                <ul class="navbar-nav">
                    <li class="nav-item"><a class="nav-link" href="<?=e(blog_url(''))?>">Home</a></li>
                    <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('about.html'))?>">About Us</a></li>
                    <li class="has-dropdown nav-item">
                        <a class="nav-link" href="<?=e(blog_url('service.html'))?>">Services <i class="fas fa-chevron-down"></i></a>
                        <ul class="sub-menu list-unstyled">
                            <li><a href="<?=e(blog_url('migraine-doctor-hadapsar-pune.html'))?>">Headache &amp; Migraine</a></li>
                            <li><a href="<?=e(blog_url('allergy-doctor-magarpatta-pune.html'))?>">Allergy</a></li>
                            <li><a href="<?=e(blog_url('asthma-clinic-hadapsar-pune.html'))?>">Asthma</a></li>
                            <li><a href="<?=e(blog_url('best-pcod-doctor-magarpatta-pune.html'))?>">PCOD &amp; Women's Health</a></li>
                            <li><a href="<?=e(blog_url('top-thyroid-clinic-in-hadapsar-pune.html'))?>">Thyroid</a></li>
                            <li><a href="<?=e(blog_url('piles-doctor-in-magarpatta-pune.html'))?>">Piles</a></li>
                            <li><a href="<?=e(blog_url('hair-fall-clinic-in-hadapsar-pune.html'))?>">Hair Fall</a></li>
                            <li><a href="<?=e(blog_url('best-joint-pain-treatment-in-hadapsar-pune.html'))?>">Joint Pain &amp; Arthritis</a></li>
                            <li><a href="<?=e(blog_url('kidney-stone-doctor-in-magarpatta-pune.html'))?>">Kidney Stone</a></li>
                            <li><a href="<?=e(blog_url('expert-diabetes-clinic-in-hadapsar-pune.html'))?>">Diabetes Care</a></li>
                        </ul>
                    </li>
                    <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('faq.html'))?>">Faq</a></li>
                    <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('appointment.html'))?>">Appointment</a></li>
                    <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('gallery.html'))?>">Gallery</a></li>
                    <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('results.html'))?>">Results</a></li>
                    <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('blog-dynamic.php'))?>">Blog</a></li>
                    <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('contact.html'))?>">Contact</a></li>
                </ul>
                <div class="menu-right-info">
                    <div class="number-info">
                        <div class="icon"><img src="<?=e(blog_url('assets/img/phone.png'))?>" alt=""></div>
                        <div>
                            <a class="number d-block" href="tel:09923104908" style="line-height: 1.2;">099231 04908</a>
                            <a class="number d-block" href="tel:9359977812" style="font-size: 16px; line-height: 1.2;">9359977812</a>
                        </div>
                    </div>
                </div>
            </div>
        </nav>
    </div>

    <div class="offcanvas-overlay position-fixed top-0 start-0 w-100 h-100"></div>
    <div class="offcanvas-menu position-fixed">
        <div class="header-top d-flex align-items-center justify-content-between gap-4">
            <div class="logo"><a href="<?=e(blog_url(''))?>"><img src="<?=e(blog_url('assets/img/logo/sparsh-logo.png'))?>" alt="Sparsh Homoeopathic Clinic" style="height: 60px; width: auto;"></a></div>
            <button class="offcasvas-close black-bg border-0 text-white d-flex align-items-center justify-content-center rounded-pill"><i class="fa-regular fa-xmark"></i></button>
        </div>
        <span class="action-title">Happy You’re Here</span>
        <a href="<?=e(blog_url('appointment.html'))?>" class="news-btn"><span class="text"><span class="text-default">book appointment <i class="fa-regular fa-arrow-up-right"></i></span><span class="text-hover">book appointment <i class="fa-regular fa-arrow-up-right"></i></span></span></a>
        <div class="offcanvas_gallery d-none d-lg-block">
            <img class="gallery_img" src="<?=e(blog_url('assets/img/header/offcanvas1.jpg'))?>" alt="gallery">
            <img class="gallery_img" src="<?=e(blog_url('assets/img/header/offcanvas2.jpg'))?>" alt="gallery">
            <img class="gallery_img" src="<?=e(blog_url('assets/img/header/offcanvas3.jpg'))?>" alt="gallery">
            <img class="gallery_img" src="<?=e(blog_url('assets/img/header/offcanvas4.jpg'))?>" alt="gallery">
        </div>
        <div class="off-contact-info">
            <span class="info-title">Contact Info</span>
            <div class="contact-details"><span class="sub-info">Phone</span><p><a href="tel:09923104908">099231 04908</a> / <a href="tel:9359977812">9359977812</a></p></div>
            <div class="contact-details"><span class="sub-info">Email</span><p><a href="mailto:info@sparshhomoeopathy.com">info@sparshhomoeopathy.com</a></p></div>
            <div class="contact-details"><span class="sub-info">Location</span><p>E-22, 2nd floor, Kanchanjunga apartment, magarpatta chowk, 28, behind SBI Bank, Hadapsar, Pune, Maharashtra 411028</p></div>
        </div>
        <div class="social-icon-list">
            <span class="follow-title">Follow us:</span>
            <div class="social-icon d-flex align-items-center">
                <a href="https://www.facebook.com/sparshhomoeopathicclinic" target="_blank" rel="noopener"><i class="fab fa-facebook-f"></i></a>
                <a href="https://www.instagram.com/homeopath.drkavitabhapkar/" target="_blank" rel="noopener"><i class="fab fa-instagram"></i></a>
                <a href="https://wa.me/919923104908" target="_blank" rel="noopener"><i class="fab fa-whatsapp"></i></a>
            </div>
        </div>
    </div>

    <div class="mobile-menu-area d-block d-xl-none">
        <div class="container">
            <div class="mobile-topbar">
                <div class="d-flex justify-content-between align-items-center">
                    <div class="logo"><a href="<?=e(blog_url(''))?>"><img src="<?=e(blog_url('assets/img/logo/sparsh-logo.png'))?>" alt="Sparsh Homoeopathic Clinic" style="height: 100px; width: auto;"></a></div>
                    <div class="menu-search d-flex align-items-center gap-4"><div class="bars"><span></span><span></span><span></span></div></div>
                </div>
            </div>
        </div>
        <div class="mobile-menu-overlay"></div>
        <div class="mobile-menu-main">
            <div class="logo"><a href="<?=e(blog_url(''))?>"><img src="<?=e(blog_url('assets/img/logo/sparsh-logo.png'))?>" alt="Sparsh Homoeopathic Clinic" style="height: 60px; width: auto;"></a></div>
            <div class="close-mobile-menu"><i class="fas fa-times"></i></div>
            <div class="menu-body">
                <div class="menu-list">
                    <ul class="list-unstyled">
                        <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('https://sparshhomeopathic.com'))?>">Home</a></li>
                        <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('about.html'))?>">About Us</a></li>
                        <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('service.html'))?>">Services</a></li>
                        <li class="has-dropdown nav-item">
                            <a class="nav-link" href="javascript:void(0)">Pages <i class="fas fa-chevron-down"></i></a>
                            <ul class="sub-menu list-unstyled">
                                <li><a href="<?=e(blog_url('faq.html'))?>">Faq</a></li>
                                <li><a href="<?=e(blog_url('appointment.html'))?>">Appointment</a></li>
                                <li><a href="<?=e(blog_url('gallery.html'))?>">Gallery</a></li>
                                <li><a href="<?=e(blog_url('blog-dynamic.php'))?>">Blog</a></li>
                                <li><a href="<?=e(blog_url('results.html'))?>">Results</a></li>
                            </ul>
                        </li>
                        <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('blog-dynamic.php'))?>">Blog</a></li>
                        <li class="nav-item"><a class="nav-link" href="<?=e(blog_url('contact.html'))?>">Contact</a></li>
                    </ul>
                </div>
            </div>
        </div>
    </div>
</header>
<section class="blog-titlebar"><div class="container"><h1><?=e($heading)?></h1><p><a href="<?=e(blog_url('https://sparshhomeopathic.com'))?>">Home</a> <i class="fa-solid fa-angle-right"></i> <?=e($breadcrumb)?></p></div></section>
