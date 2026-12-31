(function () {
  var vid = document.getElementById('hero-bench-video');
  var vidBtn = document.getElementById('toggle-video-btn');
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (vid && vidBtn) {
    if (reduceMotion) {
      vid.removeAttribute('autoplay');
      vid.pause();
      vidBtn.textContent = 'Reproducir vídeo';
    }
    vidBtn.addEventListener('click', function () {
      if (vid.paused) {
        var playPromise = vid.play();
        if (playPromise && playPromise.catch) {
          playPromise.catch(function () {});
        }
        vidBtn.textContent = 'Pausar vídeo';
      } else {
        vid.pause();
        vidBtn.textContent = 'Reproducir vídeo';
      }
    });
  }

  var audio = document.getElementById('vo-demo-audio');
  var audioBtn = document.getElementById('play-vo-btn');

  function stopVoiceOverAudio() {
    if (audio && !audio.paused) {
      audio.pause();
    }
    if (audio) {
      audio.currentTime = 0;
    }
    if (audioBtn) {
      audioBtn.textContent = 'Escuchar comparativa VoiceOver (17 s)';
    }
  }

  if (audio && audioBtn) {
    audioBtn.addEventListener('click', function () {
      if (audio.paused) {
        var p = audio.play();
        if (p && p.catch) {
          p.catch(function () {
            audioBtn.textContent = 'Escuchar comparativa VoiceOver (17 s)';
          });
        }
        audioBtn.textContent = 'Detener audio comparativo';
      } else {
        stopVoiceOverAudio();
      }
    });
    audio.addEventListener('ended', function () {
      audioBtn.textContent = 'Escuchar comparativa VoiceOver (17 s)';
    });
  }

  var tabs = Array.prototype.slice.call(document.querySelectorAll('.tab-btn[role="tab"]'));
  function activateTab(selectedTab, moveFocus) {
    if (selectedTab && selectedTab.id !== 'tab-vo') {
      stopVoiceOverAudio();
    }
    tabs.forEach(function (tab) {
      var active = tab === selectedTab;
      tab.setAttribute('aria-selected', active ? 'true' : 'false');
      tab.setAttribute('tabindex', active ? '0' : '-1');
      var panel = document.getElementById(tab.getAttribute('aria-controls'));
      if (panel) {
        if (active) {
          panel.removeAttribute('hidden');
        } else {
          panel.setAttribute('hidden', '');
        }
      }
    });
    if (moveFocus && selectedTab) {
      selectedTab.focus();
    }
  }

  tabs.forEach(function (tab, idx) {
    tab.addEventListener('click', function () {
      activateTab(tab, false);
    });
    tab.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowRight' || ev.key === 'ArrowDown') {
        ev.preventDefault();
        activateTab(tabs[(idx + 1) % tabs.length], true);
      } else if (ev.key === 'ArrowLeft' || ev.key === 'ArrowUp') {
        ev.preventDefault();
        activateTab(tabs[(idx - 1 + tabs.length) % tabs.length], true);
      } else if (ev.key === 'Home') {
        ev.preventDefault();
        activateTab(tabs[0], true);
      } else if (ev.key === 'End') {
        ev.preventDefault();
        activateTab(tabs[tabs.length - 1], true);
      }
    });
  });

  var CHECKER_MATRIX = {
    agency: {
      overlay: {
        title: 'Modalidad recomendada: Marca Blanca para Estudio Web (750 € + IVA · 4 días hábiles)',
        body: 'Si vuestro cliente supera 10 empleados o 2 M€ de facturación, ni una nota alta en Lighthouse ni un widget overlay cubren el Art. 30 de la Ley 11/2023 (multas de 30.001 € a 90.000 €). Recibís documento editable y PDF 100% sin logotipo de MolinaQA, parches exactos para vuestro stack, vídeos MP4 y 1 re-test incluido (reventa habitual: 1.800 € a 3.000 € + IVA).',
        ctaText: 'Pedir clip gratuito de 15 s / Marca Blanca (750 € + IVA)',
        ctaHref: 'mailto:javier@molinaqa.es?subject=Marca%20Blanca%20Estudio%20Web%20(750%E2%82%AC)%20%C2%B7%20Sustituir%20Overlay'
      },
      launch: {
        title: 'Prelanzamiento en Marca Blanca para Estudio Web (750 € + IVA · 4 días hábiles)',
        body: 'Momento óptimo antes de abrir tráfico real: pasadme la URL de staging o preproducción y os grabo sin coste en 24 h un clip de 15 segundos en móvil físico. Entregáis el proyecto nuevo a vuestro cliente limpio de bloqueos UNE-EN 301 549 y con acta de re-test bajo vuestra propia marca.',
        ctaText: 'Enviar URL de staging para clip gratuito de 15 s',
        ctaHref: 'mailto:javier@molinaqa.es?subject=Clip%2015s%20Staging%20%C2%B7%20Marca%20Blanca%20Estudio%20Web'
      },
      live: {
        title: 'Auditoría en Marca Blanca sobre Tienda en Producción (750 € + IVA · 4 días hábiles)',
        body: 'Para clientes en producción que os piden cumplir la Ley 11/2023 o resolver caídas de conversión en checkout móvil sin desviar horas de vuestros desarrolladores senior. Entregable limpio sin rastro de MolinaQA con fragmentos exactos en Liquid, PrestaShop, PHP o React.',
        ctaText: 'Consultar disponibilidad Marca Blanca (750 € + IVA)',
        ctaHref: 'mailto:javier@molinaqa.es?subject=Marca%20Blanca%20Produccion%20(750%E2%82%AC)%20%C2%B7%20Estudio%20Web'
      }
    },
    pyme: {
      overlay: {
        title: 'Alerta de exposición Ley 11/2023 · Embudo Pyme E-Commerce (890 € + IVA · 5 días hábiles)',
        body: 'Al superar 10 empleados o 2 M€ estáis obligados desde el 28 de junio de 2025. Los widgets flotantes han sido desaconsejados por la Comisión Europea porque no entran en Redsys, Stripe ni Bizum ni quitan user-scalable=no. Auditamos el código real en iOS y Android físicos con guía clara para vuestro informático y 1 comprobación final incluida.',
        ctaText: 'Sustituir widget por conformidad real (890 € + IVA)',
        ctaHref: 'mailto:javier@molinaqa.es?subject=Auditoria%20Pyme%20Con%20Overlay%20(890%E2%82%AC)%20%C2%B7%20Ley%2011%2F2023'
      },
      launch: {
        title: 'Revisión Quirúrgica Pre-Lanzamiento para Pyme (890 € + IVA · 5 días hábiles)',
        body: 'Salir con un rediseño nuevo sin probarlo en iPhone SE al 200% ni con lectores de voz suele bloquear pedidos móviles desde la primera semana. Revisamos buscador, filtros, variantes, carrito y pasarela en preproducción con 1 re-test incluido antes o justo después de publicar.',
        ctaText: 'Reservar auditoría pre-lanzamiento Pyme (890 € + IVA)',
        ctaHref: 'mailto:javier@molinaqa.es?subject=Auditoria%20Pre-Lanzamiento%20Pyme%20(890%E2%82%AC)%20%C2%B7%20Ley%2011%2F2023'
      },
      live: {
        title: 'Sujeto obligado Ley 11/2023 · Embudo Pyme en Producción (890 € + IVA · 5 días hábiles)',
        body: 'Al superar el umbral de microempresa (+10 empleados o +2 M€), el Título I de la Ley 11/2023 exige cumplir UNE-EN 301 549 (infracciones graves de 30.001 € a 90.000 € vía RDL 1/2013). Recorremos manualmente todo el embudo de compra en cuatro dispositivos físicos con vídeos MP4 y guía masticada para vuestra agencia.',
        ctaText: 'Solicitar Auditoría de Embudo Pyme (890 € + IVA)',
        ctaHref: 'mailto:javier@molinaqa.es?subject=Auditoria%20Embudo%20Pyme%20Produccion%20(890%E2%82%AC)'
      }
    },
    micro: {
      overlay: {
        title: 'Exenta de sanción Ley 11/2023 · Podéis ahorraros la cuota del widget overlay',
        body: 'Respuesta honesta: con menos de 10 empleados y menos de 2 M€ anuales (sin pertenecer a un grupo mayor) estáis exentos del régimen sancionador del Título I. Pagar una suscripción por un widget flotante no os aporta cobertura legal necesaria ni arregla el pago móvil; solo tiene sentido auditar si optáis a subvenciones o detectáis carritos abandonados.',
        ctaText: 'Consultar duda puntual sin compromiso',
        ctaHref: 'mailto:javier@molinaqa.es?subject=Consulta%20Microempresa%20Overlay'
      },
      launch: {
        title: 'Exenta de sanción Ley 11/2023 · Revisión opcional orientada a conversión y ayudas',
        body: 'Legalmente no tenéis obligación sancionable bajo el Título I al ser microempresa (<10 empleados y <2 M€). Antes de lanzar solo os compensa una revisión en hardware físico si el proyecto exige justificar accesibilidad para ayudas públicas (Kit Digital / licitaciones) o si vendéis a público sénior que usa letra al 200%.',
        ctaText: 'Consultar caso de lanzamiento o subvención',
        ctaHref: 'mailto:javier@molinaqa.es?subject=Consulta%20Microempresa%20Lanzamiento'
      },
      live: {
        title: 'Exención legal general en producción (Microempresa < 10 empleados y < 2 M€)',
        body: 'Si vuestra empresa no supera ni 10 trabajadores ni 2 M€ de facturación anual (ni forma parte de un grupo empresarial que los supere), estáis exentos del Título I de la Ley 11/2023. Solo necesitaríais auditar si licitáis con la Administración o queréis corregir pérdidas de pedidos reales en móvil.',
        ctaText: 'Hacer consulta puntual por correo',
        ctaHref: 'mailto:javier@molinaqa.es?subject=Consulta%20Puntual%20Microempresa'
      }
    }
  };

  var currentProfile = 'agency';
  var currentState = 'overlay';
  var profileBtns = Array.prototype.slice.call(document.querySelectorAll('.choice-btn[data-profile]'));
  var stateBtns = Array.prototype.slice.call(document.querySelectorAll('.choice-btn[data-state]'));
  var outTitle = document.getElementById('chk-title');
  var outBody = document.getElementById('chk-body');
  var outCta = document.getElementById('chk-cta');

  function updateChecker() {
    if (!outTitle || !outBody || !outCta) return;
    var entry = (CHECKER_MATRIX[currentProfile] && CHECKER_MATRIX[currentProfile][currentState]) || CHECKER_MATRIX.agency.overlay;
    outTitle.textContent = entry.title;
    outBody.textContent = entry.body;
    outCta.textContent = entry.ctaText;
    outCta.setAttribute('href', entry.ctaHref);
  }

  profileBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      currentProfile = btn.getAttribute('data-profile');
      profileBtns.forEach(function (b) {
        b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
      });
      updateChecker();
    });
  });

  stateBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      currentState = btn.getAttribute('data-state');
      stateBtns.forEach(function (b) {
        b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
      });
      updateChecker();
    });
  });
})();
