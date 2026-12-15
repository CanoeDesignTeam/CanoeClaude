// 스크롤 등장 효과: 각 영역의 텍스트를 0.12초 간격으로 표시합니다.
// JavaScript 미지원 및 동작 줄이기 설정에서는 모든 내용을 즉시 표시합니다.
const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
const revealGroups = [
    '.hero-copy',
    '.resource-card',
    '.section-heading',
    '.question-list li',
    '.closing > div',
    '.followup-inner',
    '.location-heading > div',
    '.info-group',
    '.site-footer .footer-inner > div'
];

if ('IntersectionObserver' in window && !motionPreference.matches) {
    const revealItems = [];
    const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            entry.target.classList.add('is-visible');
            revealObserver.unobserve(entry.target);
        });
    }, {
        threshold: 0.08,
        rootMargin: '0px 0px -24px 0px'
    });

    document.querySelectorAll(revealGroups.join(', ')).forEach((group) => {
        Array.from(group.children).forEach((element, index) => {
            if (element.matches('meta, button, script')) return;
            element.classList.add('scroll-reveal');
            element.style.setProperty('--reveal-delay', `${Math.min(index, 3) * 120}ms`);
            revealItems.push(element);
            revealObserver.observe(element);
        });
    });

    // 키보드로 링크에 접근할 때도 바로 읽을 수 있도록 표시합니다.
    document.addEventListener('focusin', (event) => {
        const element = event.target.closest('.scroll-reveal');
        if (element) element.classList.add('is-visible');
    });

    motionPreference.addEventListener('change', (event) => {
        if (!event.matches) return;
        revealObserver.disconnect();
        revealItems.forEach((element) => element.classList.add('is-visible'));
    });
}
