  <script>
    (() => {
      const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      const hero = document.querySelector(".hero");
      const heroVisual = document.querySelector(".hero-visual");
      const heroPhoto = document.querySelector(".hero-photo");
      const root = document.documentElement;

      /* 상단 메뉴 상태 · 스크롤 진행 바 · 5 패럴랙스 */
      let ticking = false;
      const onScroll = () => {
        const y = window.scrollY;
        const heroH = hero ? hero.offsetHeight : 0;
        document.body.classList.toggle("is-scrolled", y > heroH - 90);
        const max = document.documentElement.scrollHeight - window.innerHeight;
        root.style.setProperty("--progress", max > 0 ? (y / max).toFixed(4) : 0);

        if (!reduce && heroPhoto && y < heroH) {
          heroPhoto.style.transform = `translate3d(0, ${Math.min(y, heroH) * 0.05}px, 0) scale(1.08)`;
        }
        ticking = false;
      };
      window.addEventListener("scroll", () => {
        if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
      }, { passive: true });
      window.addEventListener("resize", onScroll);
      onScroll();

      /* 현재 섹션 메뉴 표시 */
      const links = [...document.querySelectorAll(".nav-link")];
      const sectionObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          links.forEach((link) => link.classList.toggle("is-current", link.getAttribute("href") === `#${entry.target.id}`));
        });
      }, { rootMargin: "-45% 0px -50% 0px" });
      links.forEach((link) => {
        const target = document.querySelector(link.getAttribute("href"));
        if (target) sectionObserver.observe(target);
      });

      /* 팔로워 반응 캐러셀 버튼 */
      const reactionCarousel = document.querySelector("[data-reaction-carousel]");
      document.querySelectorAll("[data-reaction-scroll]").forEach((button) => {
        button.addEventListener("click", () => {
          if (!reactionCarousel) return;
          const card = reactionCarousel.querySelector(".reaction-card");
          const distance = card ? card.getBoundingClientRect().width + 14 : 300;
          const direction = button.dataset.reactionScroll === "next" ? 1 : -1;
          reactionCarousel.scrollBy({ left: distance * direction, behavior: reduce ? "auto" : "smooth" });
        });
      });


      /* 이메일 복사 버튼 */
      document.querySelectorAll(".copy-email").forEach((button) => {
        const tag = button.querySelector(".copy-tag");
        const idle = tag.textContent;
        const status = document.createElement("span");
        status.className = "sr-only"; status.setAttribute("aria-live", "polite");
        button.after(status);
        let timer;
        const fallbackCopy = (text) => {
          const area = document.createElement("textarea");
          area.value = text; area.setAttribute("readonly", "");
          area.style.cssText = "position:fixed;top:0;left:0;opacity:0";
          document.body.appendChild(area); area.select();
          let ok = false; try { ok = document.execCommand("copy"); } catch (e) {}
          area.remove(); return ok;
        };
        button.addEventListener("click", async () => {
          const text = button.dataset.copy;
          let ok = false;
          try { if (navigator.clipboard && window.isSecureContext) { await navigator.clipboard.writeText(text); ok = true; } } catch (e) {}
          if (!ok) ok = fallbackCopy(text);
          if (!ok) { window.location.href = `mailto:${text}`; return; }
          button.classList.add("is-copied");
          tag.textContent = button.dataset.done;
          status.textContent = button.dataset.done;
          clearTimeout(timer);
          timer = setTimeout(() => { button.classList.remove("is-copied"); tag.textContent = idle; status.textContent = ""; }, 2400);
        });
      });

      if (reduce) return;

      /* 2 마키: 브랜드 목록을 두 줄로 나눠 흐르게 (복제본은 보조기기에서 숨김) */
      const cloud = document.querySelector(".brand-cloud:not(.brand-static)");
      if (cloud) {
        const items = [...cloud.children];
        const half = Math.ceil(items.length / 2);
        const marquee = document.createElement("div");
        marquee.className = "marquee";
        [items.slice(0, half), items.slice(half)].forEach((group, index) => {
          const row = document.createElement("div");
          row.className = "marquee-row";
          const track = document.createElement("div");
          track.className = "marquee-track";
          track.style.setProperty("--marquee-duration", `${group.length * 4.2 + index * 6}s`);
          group.forEach((item) => track.appendChild(item));
          group.forEach((item) => {
            const clone = item.cloneNode(true);
            clone.setAttribute("aria-hidden", "true");
            track.appendChild(clone);
          });
          row.appendChild(track);
          marquee.appendChild(row);
        });
        cloud.replaceWith(marquee);
      }

      /* 1 페이드 인 · 4 스태거 · 6 슬라이드 인 대상 지정 */
      const mark = (selector, mode, stagger = true, columns = 0) => {
        document.querySelectorAll(selector).forEach((el, index) => {
          el.dataset.reveal = mode;
          const i = columns ? index % columns : index;
          if (stagger) el.style.setProperty("--i", i);
        });
      };

      const wide = window.innerWidth > 920;
      mark(".section-head > div", "up", false);
      document.querySelectorAll(".section-head > p").forEach((el) => { el.dataset.reveal = "up"; el.style.setProperty("--i", 1); });
      mark(".partner-list", "up", false);
      mark(".stats-grid > *", "up");
      mark(".insight-grid > *", "up");
      mark("#about .intro-grid > *", "up");
      mark("#fit .intro-grid > *", "up");
      document.querySelectorAll(".audience-detail-card").forEach((el, i) => { el.dataset.reveal = wide ? (i ? "right" : "left") : "up"; });
      mark(".funnel-card", "up");
      mark(".performance-card", "up", true, wide ? 4 : 2);
      mark(".reaction-card", "right");
      mark(".offer-card", "up");
      mark(".contact-panel", "zoom", false);
      mark(".stats-grid, .insight-grid, .offer-grid, .funnel-grid", "line", false);

      const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          const el = entry.target;
          el.classList.add("is-in");
          const delay = (parseFloat(el.style.getPropertyValue("--i")) || 0) * 110 + 1000;
          setTimeout(() => el.classList.add("is-done"), delay);
          revealObserver.unobserve(el);
        });
      }, { threshold: 0.15, rootMargin: "0px 0px -6% 0px" });
      document.querySelectorAll("[data-reveal]").forEach((el) => revealObserver.observe(el));

      /* 빠르게 넘겨서 관찰을 건너뛴 요소도 지나간 뒤에는 보이게 */
      let pending = [...document.querySelectorAll("[data-reveal]")];
      let sweepQueued = false;
      const sweep = () => {
        sweepQueued = false;
        pending = pending.filter((el) => {
          if (el.classList.contains("is-in")) return false;
          if (el.getBoundingClientRect().top < window.innerHeight * 0.9) {
            el.classList.add("is-in");
            setTimeout(() => el.classList.add("is-done"), 1000);
            revealObserver.unobserve(el);
            return false;
          }
          return true;
        });
        if (!pending.length) window.removeEventListener("scroll", queueSweep);
      };
      const queueSweep = () => { if (!sweepQueued) { sweepQueued = true; setTimeout(sweep, 120); } };
      window.addEventListener("scroll", queueSweep, { passive: true });

      /* 3 카운트업: 숫자가 0부터 목표값까지 올라감 */
      const easeOut = (t) => 1 - Math.pow(1 - t, 4);
      const counters = [...document.querySelectorAll(".stat-card strong, .insight-card strong, .metric b")]
        .map((el) => {
          const text = el.textContent.trim();
          const match = text.match(/^([\d,]+(?:\.\d+)?)(\D*)$/);
          if (!match) return null;
          const raw = match[1];
          return {
            el,
            text,
            target: parseFloat(raw.replace(/,/g, "")),
            decimals: (raw.split(".")[1] || "").length,
            commas: raw.includes(","),
            suffix: match[2]
          };
        })
        .filter(Boolean);

      const format = (c, value) => {
        const fixed = value.toFixed(c.decimals);
        const [int, dec] = fixed.split(".");
        const withCommas = c.commas ? int.replace(/\B(?=(\d{3})+(?!\d))/g, ",") : int;
        return (dec ? `${withCommas}.${dec}` : withCommas) + c.suffix;
      };

      const countObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          const c = counters.find((item) => item.el === entry.target);
          countObserver.unobserve(entry.target);
          if (!c) return;
          const duration = 1800;
          const start = performance.now();
          const step = (now) => {
            const t = Math.min(1, (now - start) / duration);
            c.el.textContent = t < 1 ? format(c, c.target * easeOut(t)) : c.text;
            if (t < 1) requestAnimationFrame(step);
          };
          requestAnimationFrame(step);
        });
      }, { threshold: 0.6 });

      counters.forEach((c) => {
        c.el.setAttribute("aria-label", c.text);
        c.el.textContent = format(c, 0);
        countObserver.observe(c.el);
      });
    })();
  </script>
