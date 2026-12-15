// 고객 이름 표시: 링크 뒤에 ?name=홍길동 을 붙이면 "To. 홍길동님께"로 바뀝니다.
// 값이 없거나 형식이 맞지 않으면 기본값("고객")을 그대로 보여줍니다.
(() => {
    const raw = new URLSearchParams(window.location.search).get('name');
    if (!raw) return;
    const name = raw.trim().replace(/님$/, '');
    if (!/^[가-힣a-zA-Z\s]{1,12}$/.test(name)) return;
    document.querySelectorAll('[data-patient-name]').forEach((el) => {
        el.textContent = name;
    });
})();

// 스크롤 등장 효과: 각 영역의 텍스트를 0.12초 간격으로 표시합니다.
// JavaScript 미지원 및 동작 줄이기 설정에서는 모든 내용을 즉시 표시합니다.
const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
const revealGroups = [
    '.section-heading',
    '.step-list',
    '.question-list',
    '.closing',
    '.channel-grid',
    '.followup-inner',
    '.visit-info'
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
            if (element.matches('meta, script')) return;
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

// 모바일 하단 고정 버튼: 첫 화면·마지막 문의 버튼이 화면에 보일 때는 숨깁니다.
(() => {
    const sticky = document.querySelector('.sticky-cta');
    const anchors = document.querySelectorAll('.contact-box, .followup .kakao-button');
    if (!sticky || !anchors.length || !('IntersectionObserver' in window)) return;
    const visible = new Set();
    let passedHero = false;
    const hero = document.querySelector('.contact-box');
    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) visible.add(entry.target);
            else visible.delete(entry.target);
            if (entry.target === hero && !entry.isIntersecting) {
                passedHero = entry.boundingClientRect.top < 0;
            }
        });
        sticky.classList.toggle('is-shown', passedHero && visible.size === 0);
    });
    anchors.forEach((el) => observer.observe(el));
})();
