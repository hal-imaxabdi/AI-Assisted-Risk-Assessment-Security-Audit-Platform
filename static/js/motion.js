if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches && window.gsap && window.Lenis) {
    document.querySelectorAll('.sidebar, .modal-overlay').forEach(el => el.setAttribute('data-lenis-prevent', ''));

    const lenis = new Lenis();
    gsap.ticker.add(time => lenis.raf(time * 1000));
    gsap.ticker.lagSmoothing(0);

    gsap.from('.content-area > *', { opacity: 0, y: 6, duration: 0.25, stagger: 0.04, clearProps: 'all' });

    const observer = new MutationObserver(changes => changes.forEach(({ target }) => {
        if (target.classList.contains('active')) {
            gsap.from(target.querySelector('.modal'), { opacity: 0, scale: 0.97, duration: 0.18, clearProps: 'all' });
        }
    }));
    document.querySelectorAll('.modal-overlay').forEach(el => observer.observe(el, { attributeFilter: ['class'] }));
}
