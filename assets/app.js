/* World Climate Atlas - Interactive Zero-Backend Explorer */
(function () {
  "use strict";

  const PALETTE = {
    11: "#E4E1DB", 21: "#F2B980", 31: "#D95F02",
    12: "#8AB8D8", 22: "#9E93A6", 32: "#994D32",
    13: "#1C6BA0", 23: "#2E4A6E", 33: "#2E1E36",
  };
  const TEXT_ON_SWATCH = {
    11: "#1D2024", 21: "#1D2024", 31: "#000000",
    12: "#1D2024", 22: "#1D2024", 32: "#FFFFFF",
    13: "#FFFFFF", 23: "#FFFFFF", 33: "#FFFFFF",
  };
  const CLASS_LABELS = {
    11: "Cool & Dry", 21: "Moderate & Dry", 31: "Hot & Dry",
    12: "Cool & Moderate", 22: "Moderate & Moderate", 32: "Hot & Moderate",
    13: "Cool & Wet", 23: "Moderate & Wet", 33: "Hot & Wet",
  };

  let allCountries = [];
  let filtered = [];
  let activeContinent = "All";
  let activeClass = null;
  let activeTier = "all";
  let activeSort = "name";
  let searchQuery = "";
  let plotMode = "means";
  let activeRank = "t_rng";
  let activeModalIso = null;
  let activeModalView = "map";
  let lastModalOpener = null;
  let lastLightboxOpener = null;

  const $ = (sel) => document.querySelector(sel);
  const fmtInt = (n) => (n == null ? "-" : (Math.round(n) || 0).toLocaleString("en-US"));
  const fmtArea = (a) => (a >= 10 ? `${Math.round(a).toLocaleString("en-US")} km\u00B2` : `${a.toFixed(2)} km\u00B2`);

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  /* Theme */
  function initTheme() {
    const saved = localStorage.getItem("wca_theme");
    const theme = saved === "dark" || saved === "light" ? saved : "light";
    document.documentElement.setAttribute("data-theme", theme);
    $("#themeToggle").addEventListener("click", () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      localStorage.setItem("wca_theme", next);
      renderScatter();
    });
  }

  /* Hero 3x3 Interactive Legend (rows top=wet -> bottom=dry, cols cool -> hot) */
  function renderHeroLegend() {
    const el = $("#heroLegend");
    const order = [13, 23, 33, 12, 22, 32, 11, 21, 31];
    el.innerHTML = order
      .map(
        (c) =>
          `<button type="button" class="leg-btn" data-cls="${c}" title="Filter by dominant class ${c}: ${CLASS_LABELS[c]}" style="background:${PALETTE[c]};color:${TEXT_ON_SWATCH[c]}">${c}</button>`
      )
      .join("");
    el.addEventListener("click", (e) => {
      const btn = e.target.closest(".leg-btn");
      if (!btn) return;
      const cls = Number(btn.dataset.cls);
      activeClass = activeClass === cls ? null : cls;
      el.querySelectorAll(".leg-btn").forEach((b) => {
        b.classList.toggle("active", Number(b.dataset.cls) === activeClass);
      });
      applyFilters();
      document.getElementById("explore").scrollIntoView({ behavior: "smooth", block: "start" });
    });
  }

  /* Continent Pills */
  function renderContinentPills() {
    const national = allCountries.filter((c) => c.ut !== "subnational");
    const subCount = allCountries.length - national.length;
    const counts = { All: national.length };
    national.forEach((c) => {
      counts[c.ct] = (counts[c.ct] || 0) + 1;
    });
    const order = ["All", "Africa", "Asia", "Europe", "North America", "South America", "Oceania", "Antarctica"];
    const present = order.filter((k) => counts[k] > 0);
    Object.keys(counts).forEach((k) => {
      if (!present.includes(k)) present.push(k);
    });
    if (subCount > 0) {
      counts["US Regions & States"] = subCount;
      present.push("US Regions & States");
    }
    const el = $("#continentPills");
    el.innerHTML = present
      .map((k) => {
        const lbl = k === "All" ? `All Countries (${counts[k]})` : `${esc(k)} (${counts[k]})`;
        return `<button type="button" class="pill${k === activeContinent ? " active" : ""}" data-ct="${esc(k)}">${lbl}</button>`;
      })
      .join("");
    el.addEventListener("click", (e) => {
      const btn = e.target.closest(".pill");
      if (!btn) return;
      activeContinent = btn.dataset.ct;
      el.querySelectorAll(".pill").forEach((p) => p.classList.toggle("active", p.dataset.ct === activeContinent));
      applyFilters();
      renderScatter();
    });
  }

  /* Filter & Sort */
  function applyFilters() {
    const q = searchQuery.trim().toLowerCase();
    const nationalTotal = allCountries.filter((c) => c.ut !== "subnational").length;
    filtered = allCountries.filter((c) => {
      const isSub = c.ut === "subnational";
      if (activeContinent === "All") {
        if (!q && isSub) return false;
      } else if (activeContinent === "US Regions & States") {
        if (!isSub) return false;
      } else {
        if (isSub || c.ct !== activeContinent) return false;
      }
      if (activeTier !== "all" && c.tr !== activeTier) return false;
      if (activeClass !== null && c.dom !== activeClass) return false;
      if (q) {
        const hitName = c.n.toLowerCase().includes(q);
        const hitIso = c.iso.toLowerCase().includes(q);
        const hitCt = c.ct.toLowerCase().includes(q);
        const hitCity = c.ci && c.ci.some((city) => city.n.toLowerCase().includes(q));
        if (!hitName && !hitIso && !hitCt && !hitCity) return false;
      }
      return true;
    });

    const sorters = {
      name: (a, b) => a.n.localeCompare(b.n),
      area_desc: (a, b) => b.ar - a.ar,
      t_avg_desc: (a, b) => b.t_avg - a.t_avg,
      t_avg_asc: (a, b) => a.t_avg - b.t_avg,
      p_avg_desc: (a, b) => b.p_avg - a.p_avg,
      p_avg_asc: (a, b) => a.p_avg - b.p_avg,
      t_rng_desc: (a, b) => b.t_rng - a.t_rng,
      p_rng_desc: (a, b) => b.p_rng - a.p_rng,
      lr_asc: (a, b) => (a.lr ?? 999) - (b.lr ?? 999),
    };
    filtered.sort(sorters[activeSort] || sorters.name);

    const anyFilter = activeContinent !== "All" || activeTier !== "all" || activeClass !== null || q.length > 0;
    $("#resetFiltersBtn").hidden = !anyFilter;

    const subTotal = allCountries.length - nationalTotal;
    let label = "";
    if (activeContinent === "US Regions & States") {
      label = `Showing ${filtered.length} of ${subTotal}`;
    } else if (q && activeContinent === "All") {
      label = `Showing ${filtered.length} of ${allCountries.length} (incl. ${subTotal} US plates)`;
    } else {
      label = `Showing ${filtered.length} of ${nationalTotal}`;
    }
    if (activeClass !== null) label += ` \u00B7 Dominant ${activeClass} (${CLASS_LABELS[activeClass]})`;
    $("#resultsCount").textContent = label;
    renderCards();
    renderScatter();
  }

  function renderCards() {
    const grid = $("#cardsGrid");
    if (!filtered.length) {
      grid.innerHTML = `<div class="empty-state">No countries or territories match the current filters. Try clearing your search or selecting All continents.</div>`;
      return;
    }
    grid.innerHTML = filtered
      .map(
        (c) => `
      <button type="button" class="country-card" data-open="${esc(c.iso)}" aria-label="Open ${esc(c.n)} climate profile">
        <div class="card-thumb">
          <img src="outputs_web/${esc(c.s)}/map_4x5.jpg" alt="${esc(c.n)} bivariate climate map" loading="lazy" width="1000" height="1250">
        </div>
        <div class="card-body">
          <div class="card-title-row">
            <span class="card-name">${esc(c.n)}</span>
            <span class="card-iso">${esc(c.iso)}</span>
          </div>
          <div class="card-stats">
            <span>${c.t_avg.toFixed(1)}&deg;C</span>
            <span>${fmtInt(c.p_avg)} mm/yr</span>
          </div>
          <div class="card-dom">
            <span class="dom-dot" style="background:${PALETTE[c.dom]}"></span>
            <span>${esc(c.dom_l)} (${c.dom_p.toFixed(0)}%)</span>
          </div>
        </div>
      </button>`
      )
      .join("");
  }

  /* Global SVG Climate-Space Scatter */
  function renderScatter() {
    const svg = $("#globalScatter");
    if (!allCountries.length) return;

    const isDark = document.documentElement.getAttribute("data-theme") === "dark";
    const gridCol = isDark ? "rgba(255,255,255,0.10)" : "#E5E7EB";
    const axisCol = isDark ? "rgba(255,255,255,0.28)" : "#AEB4BA";
    const textCol = isDark ? "#CBD5E1" : "#4B525A";

    const W = 920, H = 460;
    const m = { l: 74, r: 28, t: 24, b: 56 };
    const pw = W - m.l - m.r;
    const ph = H - m.t - m.b;

    const isMean = plotMode === "means";
    const national = allCountries.filter((c) => c.ut !== "subnational");
    const matchedIsos = new Set(filtered.map((c) => c.iso));
    const xs = national.map((c) => (isMean ? c.t_avg : c.t_rng));

    const xMin = isMean ? Math.floor(Math.min(...xs) - 2) : 0;
    const xMax = isMean ? Math.ceil(Math.max(...xs) + 2) : Math.ceil(Math.max(...xs) + 3);
    const yMinLog = isMean ? Math.log10(8) : Math.log10(1);
    const yMaxLog = isMean ? Math.log10(8000) : Math.log10(16000);

    const sx = (v) => m.l + ((v - xMin) / Math.max(xMax - xMin, 1)) * pw;
    const sy = (v) => m.t + (1 - (Math.log10(Math.max(v, isMean ? 8 : 1)) - yMinLog) / (yMaxLog - yMinLog)) * ph;

    const xTicks = isMean ? [-30, -20, -10, 0, 10, 20, 30] : [0, 10, 20, 30, 40, 50, 60];
    const yTicks = isMean ? [10, 25, 50, 100, 250, 500, 1000, 2500, 5000] : [1, 10, 50, 100, 500, 1000, 5000, 10000];

    let out = "";
    xTicks.forEach((t) => {
      if (t < xMin || t > xMax) return;
      const x = sx(t);
      out += `<line x1="${x}" y1="${m.t}" x2="${x}" y2="${m.t + ph}" stroke="${gridCol}" stroke-width="1"/>`;
      out += `<text x="${x}" y="${m.t + ph + 19}" text-anchor="middle" fill="${textCol}" font-size="11.5" font-family="ui-monospace,Consolas,monospace">${t}</text>`;
    });
    yTicks.forEach((t) => {
      const y = sy(t);
      if (y < m.t || y > m.t + ph) return;
      out += `<line x1="${m.l}" y1="${y}" x2="${m.l + pw}" y2="${y}" stroke="${gridCol}" stroke-width="1"/>`;
      out += `<text x="${m.l - 10}" y="${y + 4}" text-anchor="end" fill="${textCol}" font-size="11.5" font-family="ui-monospace,Consolas,monospace">${t.toLocaleString("en-US")}</text>`;
    });

    out += `<line x1="${m.l}" y1="${m.t + ph}" x2="${m.l + pw}" y2="${m.t + ph}" stroke="${axisCol}" stroke-width="1.2"/>`;
    out += `<line x1="${m.l}" y1="${m.t}" x2="${m.l}" y2="${m.t + ph}" stroke="${axisCol}" stroke-width="1.2"/>`;
    out += `<text x="${m.l + pw / 2}" y="${H - 12}" text-anchor="middle" fill="${textCol}" font-size="12.5" font-weight="600">${isMean ? "Mean Annual Temperature, BIO1 (\u00B0C)" : "Internal Temperature Range, Max - Min (\u00B0C)"}</text>`;
    out += `<text x="18" y="${m.t + ph / 2}" text-anchor="middle" fill="${textCol}" font-size="12.5" font-weight="600" transform="rotate(-90 18 ${m.t + ph / 2})">${isMean ? "Mean Annual Precipitation, BIO12 (mm/yr, log)" : "Internal Precipitation Range (mm/yr, log)"}</text>`;

    national.forEach((c) => {
      const active = activeContinent !== "US Regions & States" && matchedIsos.has(c.iso);
      const cx = sx(isMean ? c.t_avg : c.t_rng);
      const cy = sy(isMean ? Math.max(c.p_avg, 8) : Math.max(c.p_rng, 1));
      const r = active ? (c.tr === "full" ? 5.2 : 3.8) : 3.2;
      const op = active ? 0.9 : 0.14;
      const stroke = isDark
        ? "rgba(15,23,42,0.8)"
        : (c.dom === 11 ? "rgba(29,32,36,0.58)" : "#FFFFFF");
      const strokeW = !isDark && c.dom === 11 ? "1.1" : "0.9";
      const titleText = `${c.n} (${c.iso}): ${c.t_avg.toFixed(1)}\u00B0C, ${fmtInt(c.p_avg)} mm/yr \u00B7 ${c.dom_l}`;
      out += `<circle class="scatter-dot" data-iso="${esc(c.iso)}" cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${r}" fill="${PALETTE[c.dom]}" fill-opacity="${op}" stroke="${stroke}" stroke-width="${strokeW}"><title>${esc(titleText)}</title></circle>`;
    });

    svg.innerHTML = out;
  }

  function wireScatterEvents() {
    const svg = $("#globalScatter");
    const tip = $("#scatterTooltip");
    const wrap = svg.parentElement;

    svg.addEventListener("mousemove", (e) => {
      const dot = e.target.closest(".scatter-dot");
      if (!dot) {
        tip.hidden = true;
        return;
      }
      const c = allCountries.find((x) => x.iso === dot.dataset.iso);
      if (!c) return;
      const rect = wrap.getBoundingClientRect();
      const rawLeft = e.clientX - rect.left + 14;
      const rawTop = e.clientY - rect.top - 10;
      tip.innerHTML = `<strong>${esc(c.n)}</strong> (${esc(c.iso)})<br>${esc(c.ct)} &middot; ${esc(c.dom_l)}<br>Mean: ${c.t_avg.toFixed(1)}&deg;C &middot; ${fmtInt(c.p_avg)} mm/yr<br>Range: ${c.t_rng.toFixed(1)}&deg;C &middot; ${fmtInt(c.p_rng)} mm/yr`;
      tip.hidden = false;
      const tipW = tip.offsetWidth || 210;
      const tipH = tip.offsetHeight || 72;
      const left = rawLeft + tipW > rect.width - 6
        ? Math.max(6, e.clientX - rect.left - tipW - 14)
        : Math.max(6, rawLeft);
      const top = Math.max(4, Math.min(rawTop, rect.height - tipH - 6));
      tip.style.left = `${left}px`;
      tip.style.top = `${top}px`;
    });

    svg.addEventListener("mouseleave", () => { tip.hidden = true; });
    svg.addEventListener("click", (e) => {
      const dot = e.target.closest(".scatter-dot");
      if (dot) openModal(dot.dataset.iso);
    });
  }

  /* Rankings */
  function renderRankings() {
    const full = allCountries.filter((c) => c.ut !== "subnational" && c.tr === "full");
    let items = [];
    let valFmt = (c) => "";
    if (activeRank === "t_rng") {
      items = [...full].sort((a, b) => b.t_rng - a.t_rng).slice(0, 12);
      valFmt = (c) => `${c.t_rng.toFixed(1)}&deg;C`;
    } else if (activeRank === "p_avg_hi") {
      items = [...full].sort((a, b) => b.p_avg - a.p_avg).slice(0, 12);
      valFmt = (c) => `${fmtInt(c.p_avg)} mm`;
    } else if (activeRank === "p_avg_lo") {
      items = [...full].sort((a, b) => a.p_avg - b.p_avg).slice(0, 12);
      valFmt = (c) => `${c.p_avg.toFixed(1)} mm`;
    } else if (activeRank === "t_avg_hi") {
      items = [...full].sort((a, b) => b.t_avg - a.t_avg).slice(0, 12);
      valFmt = (c) => `${c.t_avg.toFixed(1)}&deg;C`;
    } else if (activeRank === "t_avg_lo") {
      items = [...full].sort((a, b) => a.t_avg - b.t_avg).slice(0, 12);
      valFmt = (c) => `${c.t_avg.toFixed(1)}&deg;C`;
    } else if (activeRank === "lr") {
      items = full.filter((c) => c.lr != null).sort((a, b) => a.lr - b.lr).slice(0, 12);
      valFmt = (c) => `${c.lr.toFixed(2)}&deg;C / km`;
    }

    $("#rankingsList").innerHTML = items
      .map(
        (c, i) => `
      <button type="button" class="rank-row" data-open="${esc(c.iso)}">
        <span class="rank-num">#${i + 1}</span>
        <span>
          <span class="rank-name">${esc(c.n)}</span>
          <span class="rank-sub">${esc(c.ct)} &middot; ${esc(c.dom_l)}</span>
        </span>
        <span class="rank-val">${valFmt(c)}</span>
      </button>`
      )
      .join("");
  }

  /* Focus helpers */
  function getFocusable(container) {
    return Array.from(
      container.querySelectorAll(
        'a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'
      )
    ).filter((el) => !el.hidden && el.offsetParent !== null);
  }

  function trapFocus(container, e) {
    if (e.key !== "Tab") return;
    const focusable = getFocusable(container);
    if (!focusable.length) return;
    const first = focusable[0];
    const last = focusable[focusable.length - 1];
    if (e.shiftKey) {
      if (document.activeElement === first || !container.contains(document.activeElement)) {
        e.preventDefault();
        last.focus();
      }
    } else if (document.activeElement === last || !container.contains(document.activeElement)) {
      e.preventDefault();
      first.focus();
    }
  }

  function setModalViewTab(view) {
    activeModalView = view;
    document.querySelectorAll(".view-tab").forEach((t) => {
      const isAct = t.dataset.view === view;
      t.classList.toggle("active", isAct);
      t.setAttribute("aria-selected", String(isAct));
      if (isAct && $("#modalVisualPanel")) {
        $("#modalVisualPanel").setAttribute("aria-labelledby", t.id);
      }
    });
  }

  /* Country Modal */
  function openModal(iso, updateHash = true, pushHistory = false) {
    const c = allCountries.find((x) => x.iso === iso.toUpperCase());
    if (!c) return;
    const modal = $("#countryModal");
    const wasHidden = modal.hidden;
    if (wasHidden && document.activeElement && document.activeElement !== document.body) {
      lastModalOpener = document.activeElement;
    }

    activeModalIso = c.iso;

    const cellWord = c.cc === 1 ? "cell" : "cells";
    $("#modalIso").textContent = c.iso;
    $("#modalTitle").textContent = c.n;
    $("#modalSub").textContent = `${c.ct} \u00B7 ${c.tr.charAt(0).toUpperCase() + c.tr.slice(1)} (${c.cc.toLocaleString("en-US")} CHELSA ~1 km ${cellWord})`;

    setModalViewTab("map");
    updateModalImage(c);

    $("#modalReportLink").href = `https://github.com/sounny/world-climate-atlas/blob/main/reports/${c.s}/REPORT.md`;
    $("#modalCsvLink").href = `reports/${c.s}/classes.csv`;
    $("#modalJsonLink").href = `reports/${c.s}/stats.json`;

    const qj = $("#modalQuickJump");
    if (c.iso === "USA") {
      const children = allCountries.filter((x) => x.par === "USA").sort((a, b) => a.n.localeCompare(b.n));
      if (children.length) {
        qj.innerHTML = `<span class="qj-label">US Plates:</span>` + children.map((ch) => {
          const shortLbl = ch.n.replace("United States (Lower 48)", "Lower 48");
          return `<button type="button" class="chip" data-open="${esc(ch.iso)}">${esc(shortLbl)}</button>`;
        }).join("");
        qj.hidden = false;
      } else {
        qj.hidden = true;
      }
    } else if (c.par === "USA") {
      qj.innerHTML = `<button type="button" class="chip qj-back" data-open="USA">&larr; United States (Full Inset Map)</button>`;
      qj.hidden = false;
    } else {
      qj.hidden = true;
    }

    const kpis = [
      { v: `${c.t_avg.toFixed(1)}&deg;C`, l: `Mean BIO1 (${c.t_min.toFixed(1)} to ${c.t_max.toFixed(1)})` },
      { v: `${fmtInt(c.p_avg)} mm`, l: `Mean BIO12 (${fmtInt(c.p_min)} to ${fmtInt(c.p_max)})` },
      { v: fmtArea(c.ar), l: "Mapped equal area" },
      { v: `${fmtInt(c.e_max)} m`, l: `Peak elev. (min ${fmtInt(c.e_min)} m)` },
      { v: c.lr != null ? `${c.lr.toFixed(2)}&deg;C` : "N/A", l: "Temp-elev. slope / 1,000 m" },
      { v: `${c.dom_p.toFixed(1)}%`, l: `Dominant: ${c.dom_l}` },
    ];
    $("#modalKpis").innerHTML = kpis.map((k) => `<div class="kpi-box"><span class="kpi-val">${k.v}</span><span class="kpi-lbl">${esc(k.l)}</span></div>`).join("");

    const noteEl = $("#modalNote");
    const notes = [];
    if (c.iso === "MAR") notes.push("Unified Moroccan-recognized borders (GADM 4.1 MAR + ESH healed along 27.67\u00B0N).");
    if (c.emp && c.emp.length) notes.push(`Empty matrix cells (0.0%): ${c.emp.map((code) => `${code} ${CLASS_LABELS[code]}`).join(", ")}.`);
    if (c.tr !== "full") notes.push(`Small-area notice: overlaps ${c.cc} native ~1 km CHELSA ${cellWord}, so internal gradients reflect a coarse sample.`);
    if (c.fb) notes.push(`Coastal fallback used: nearest CHELSA cell sits ${c.fb} km away.`);
    if (notes.length) {
      noteEl.textContent = notes.join(" ");
      noteEl.hidden = false;
    } else {
      noteEl.hidden = true;
    }

    // 3x3 matrix ordered top=wet (13,23,33), mid (12,22,32), bottom=dry (11,21,31)
    const clsMap = Object.fromEntries(c.cls.map((x) => [x.c, x]));
    const matOrder = [13, 23, 33, 12, 22, 32, 11, 21, 31];
    $("#modalMatrix").innerHTML = matOrder
      .map((code) => {
        const r = clsMap[code];
        const empty = !r || r.p === 0;
        const txtCol = TEXT_ON_SWATCH[code];
        const meanLine = empty ? "No pixels" : `${r.t.toFixed(1)}&deg;C &middot; ${fmtInt(r.r)} mm`;
        return `<div class="mat-cell${empty ? " empty" : ""}" style="background:${PALETTE[code]};color:${txtCol}">
          <strong><span>${code}</span><span>${r ? r.p.toFixed(1) : "0.0"}%</span></strong>
          <span>${esc(CLASS_LABELS[code])}</span><br>
          <span>${meanLine}</span>
        </div>`;
      })
      .join("");

    $("#modalMeta").textContent = `Tertiles: BIO1 ${c.t1.toFixed(1)} / ${c.t2.toFixed(1)}\u00B0C \u00B7 BIO12 ${fmtInt(c.p1)} / ${fmtInt(c.p2)} mm \u00B7 ${c.prj} \u00B7 ${c.bnd}`;

    $("#modalExtremaTable").innerHTML =
      `<thead><tr><th>Extreme</th><th class="num">BIO1 (&deg;C)</th><th class="num">BIO12 (mm)</th><th class="num">Elev (m)</th><th class="num">Coords</th></tr></thead><tbody>` +
      c.ex
        .map(
          (x) =>
            `<tr><td>${esc(x.k)}</td><td class="num">${x.t.toFixed(2)}</td><td class="num">${fmtInt(x.p)}</td><td class="num">${fmtInt(x.e)}</td><td class="num">${x.la.toFixed(2)}, ${x.lo.toFixed(2)}</td></tr>`
        )
        .join("") +
      `</tbody>`;

    const cWrap = $("#modalCitiesWrap");
    if (c.ci && c.ci.length) {
      cWrap.hidden = false;
      $("#modalCitiesTable").innerHTML =
        `<thead><tr><th>City</th><th class="num">BIO1 (&deg;C)</th><th class="num">BIO12 (mm)</th><th class="num">Elev (m)</th><th>Class</th></tr></thead><tbody>` +
        c.ci
          .map(
            (city) =>
              `<tr><td>${esc(city.n)}</td><td class="num">${city.t.toFixed(2)}</td><td class="num">${fmtInt(city.p)}</td><td class="num">${fmtInt(city.e)}</td><td><span class="dom-dot" style="display:inline-block;vertical-align:middle;margin-right:4px;background:${PALETTE[city.c]}"></span>${city.c}</td></tr>`
          )
          .join("") +
        `</tbody>`;
    } else {
      cWrap.hidden = true;
    }

    modal.hidden = false;
    const modalBody = modal.querySelector(".modal-body");
    if (modalBody) modalBody.scrollTop = 0;
    document.body.style.overflow = "hidden";
    if (wasHidden) {
      const closeBtn = modal.querySelector('.modal-nav [data-close]');
      if (closeBtn) closeBtn.focus();
    }
    if (updateHash) {
      const nextUrl = `${location.pathname}${location.search}#${c.s}`;
      if (pushHistory && wasHidden) {
        history.pushState({ modalIso: c.iso }, "", nextUrl);
      } else {
        history.replaceState({ modalIso: c.iso }, "", nextUrl);
      }
    }
  }

  function updateModalImage(c) {
    const img = $("#modalImg");
    const nextSrc = activeModalView === "map"
      ? `outputs_web/${c.s}/map_4x5.jpg`
      : `outputs_web/${c.s}/summary_chart.jpg`;
    const nextAlt = activeModalView === "map"
      ? `${c.n} 4:5 bivariate thermo-pluviometric relief map`
      : `${c.n} climate-topography summary chart`;
    img.removeAttribute("src");
    img.alt = nextAlt;
    img.src = nextSrc;
  }

  function closeModal(updateHash = true) {
    const modal = $("#countryModal");
    if (modal.hidden) return;
    modal.hidden = true;
    if (!$("#lightbox").hidden) {
      $("#lightbox").hidden = true;
      $("#lightboxImg").removeAttribute("src");
    }
    document.body.style.overflow = "";
    activeModalIso = null;
    if (updateHash && location.hash && allCountries.some((c) => `#${c.s}` === location.hash.toLowerCase())) {
      history.replaceState(null, "", location.pathname + location.search);
    }
    if (lastModalOpener && typeof lastModalOpener.focus === "function" && lastModalOpener.isConnected) {
      lastModalOpener.focus();
    }
    lastModalOpener = null;
  }

  function closeLightbox() {
    const lb = $("#lightbox");
    if (lb.hidden) return;
    lb.hidden = true;
    $("#lightboxImg").removeAttribute("src");
    if (lastLightboxOpener && typeof lastLightboxOpener.focus === "function" && lastLightboxOpener.isConnected) {
      lastLightboxOpener.focus();
    }
    lastLightboxOpener = null;
  }

  function stepModal(delta) {
    if (!activeModalIso) return;
    let pool = filtered.length ? filtered : allCountries;
    let idx = pool.findIndex((c) => c.iso === activeModalIso);
    if (idx === -1) {
      const cur = allCountries.find((c) => c.iso === activeModalIso);
      if (cur && cur.par) {
        const siblings = allCountries
          .filter((x) => x.par === cur.par)
          .sort((a, b) => a.n.localeCompare(b.n));
        if (siblings.length > 1) {
          pool = siblings;
          idx = pool.findIndex((c) => c.iso === activeModalIso);
        }
      }
      if (idx === -1) {
        pool = allCountries;
        idx = pool.findIndex((c) => c.iso === activeModalIso);
      }
    }
    if (idx === -1 || !pool.length) return;
    const nextIdx = (idx + delta + pool.length) % pool.length;
    openModal(pool[nextIdx].iso);
  }

  function syncModalFromHash() {
    const hash = location.hash.replace("#", "").toUpperCase();
    if (hash && allCountries.some((c) => c.iso === hash)) {
      if (activeModalIso !== hash) {
        openModal(hash, false);
      }
    } else if (!$("#countryModal").hidden) {
      closeModal(false);
    }
  }

  /* Wiring */
  function wireGlobalEvents() {
    document.addEventListener("click", (e) => {
      const opener = e.target.closest("[data-open]");
      if (opener) {
        openModal(opener.dataset.open, true, $("#countryModal").hidden);
        return;
      }
      if (e.target.closest("[data-close]")) closeModal();
    });

    window.addEventListener("hashchange", syncModalFromHash);

    $("#searchInput").addEventListener("input", (e) => {
      searchQuery = e.target.value;
      applyFilters();
    });
    $("#tierFilter").addEventListener("change", (e) => {
      activeTier = e.target.value;
      applyFilters();
    });
    $("#sortSelect").addEventListener("change", (e) => {
      activeSort = e.target.value;
      applyFilters();
    });
    $("#resetFiltersBtn").addEventListener("click", () => {
      searchQuery = "";
      activeContinent = "All";
      activeTier = "all";
      activeSort = "name";
      activeClass = null;
      $("#searchInput").value = "";
      $("#tierFilter").value = "all";
      $("#sortSelect").value = "name";
      document.querySelectorAll("#continentPills .pill").forEach((p) => p.classList.toggle("active", p.dataset.ct === "All"));
      document.querySelectorAll("#heroLegend .leg-btn").forEach((b) => b.classList.remove("active"));
      applyFilters();
    });

    $("#surpriseBtn").addEventListener("click", () => {
      const pool = allCountries.filter((c) => c.ut !== "subnational" && c.tr === "full");
      if (!pool.length) return;
      const pick = pool[Math.floor(Math.random() * pool.length)];
      openModal(pick.iso, true, true);
    });

    document.querySelectorAll(".seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        plotMode = btn.dataset.plot;
        document.querySelectorAll(".seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
        renderScatter();
      });
    });

    $("#rankingTabs").addEventListener("click", (e) => {
      const btn = e.target.closest(".tab-btn");
      if (!btn) return;
      activeRank = btn.dataset.rank;
      document.querySelectorAll("#rankingTabs .tab-btn").forEach((b) => {
        const isAct = b === btn;
        b.classList.toggle("active", isAct);
        b.setAttribute("aria-selected", String(isAct));
      });
      $("#rankingsList").setAttribute("aria-labelledby", btn.id);
      renderRankings();
    });

    document.querySelectorAll(".view-tab").forEach((btn) => {
      btn.addEventListener("click", () => {
        setModalViewTab(btn.dataset.view);
        const c = allCountries.find((x) => x.iso === activeModalIso);
        if (c) updateModalImage(c);
      });
    });

    $("#prevCountry").addEventListener("click", () => stepModal(-1));
    $("#nextCountry").addEventListener("click", () => stepModal(1));

    $("#modalImgFrame").addEventListener("click", () => {
      const src = $("#modalImg").getAttribute("src");
      if (!src) return;
      lastLightboxOpener = document.activeElement;
      $("#lightboxImg").src = src;
      $("#lightboxImg").alt = $("#modalImg").alt;
      $("#lightbox").hidden = false;
      const lbClose = $("#lightbox .lightbox-close");
      if (lbClose) lbClose.focus();
    });
    $("#lightbox").addEventListener("click", (e) => {
      if (e.target === $("#lightbox") || e.target.closest(".lightbox-close")) {
        closeLightbox();
      }
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        if (!$("#lightbox").hidden) closeLightbox();
        else if (!$("#countryModal").hidden) closeModal();
        return;
      }
      if (!$("#lightbox").hidden) {
        trapFocus($("#lightbox"), e);
        return;
      }
      if (!$("#countryModal").hidden) {
        if (e.key === "Tab") {
          trapFocus($("#countryModal .modal-dialog"), e);
          return;
        }
        if (e.key === "ArrowLeft") stepModal(-1);
        if (e.key === "ArrowRight") stepModal(1);
        return;
      }
      const el = document.activeElement;
      const inEditable = el && (el.tagName === "INPUT" || el.tagName === "TEXTAREA" || el.tagName === "SELECT" || el.isContentEditable);
      if (e.key === "/" && !inEditable) {
        e.preventDefault();
        $("#searchInput").focus();
      }
    });
  }

  async function boot() {
    initTheme();
    renderHeroLegend();
    wireGlobalEvents();
    wireScatterEvents();

    try {
      const res = await fetch("data/atlas_data.json");
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const bundle = await res.json();
      allCountries = bundle.countries || [];
      $("#mCount").textContent = String(bundle.meta.count);
      $("#mFull").textContent = String((bundle.meta.tiers && bundle.meta.tiers.full) || 0);

      renderContinentPills();
      applyFilters();
      renderScatter();
      renderRankings();

      syncModalFromHash();
    } catch (err) {
      $("#cardsGrid").innerHTML = `<div class="empty-state">Unable to load atlas data (<code>data/atlas_data.json</code>): ${esc(err.message)}</div>`;
    }
  }

  boot();
})();
