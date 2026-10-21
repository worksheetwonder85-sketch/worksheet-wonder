/* ============================================================
   Worksheet Wonder — Freemium pack (Gumroad cutover)
   Rule: the FIRST worksheet of every topic is FREE.
   Every other worksheet is PREMIUM — its Buy button opens
   the Gumroad product page for that grade's pack.
   Gumroad handles payment AND instant delivery — buyers
   download the pack ZIP from Gumroad right after paying.
   The paid PDF files themselves are no longer on this
   website (see CUTOVER_SETUP.txt / remove-paid-pdfs.ps1).

   The Gumroad links are already filled in WW_FREEMIUM.links
   below. Include this file AFTER main.js in your pages:
     <script src="assets/js/freemium.js"></script>
   ============================================================ */
(function () {
    'use strict';

    /* ---------- GUMROAD PRODUCT LINKS (already filled in) ---------- */
    window.WW_FREEMIUM = {
        packPrice: 19,           // price shown on Buy buttons (USD, per grade pack)
        allAccessPrice: 59,      // all-grades pack price (USD)
        currency: '$',
        links: {
            /* One Gumroad product link per grade pack. */
            'default':      '',  // fallback if a grade link is missing
            'preschool':    'https://worksheetwonder.gumroad.com/l/rrvaw',
            'kindergarten': 'https://worksheetwonder.gumroad.com/l/bqmkjz',
            'grade1':       'https://worksheetwonder.gumroad.com/l/dffwbn',
            'grade2':       'https://worksheetwonder.gumroad.com/l/mdqrti',
            'grade3':       'https://worksheetwonder.gumroad.com/l/zlrle',
            'grade4':       'https://worksheetwonder.gumroad.com/l/cvslhk',
            'grade5':       'https://worksheetwonder.gumroad.com/l/bxvlec',
            'grade6':       'https://worksheetwonder.gumroad.com/l/agjxoo',
            'all':          'https://worksheetwonder.gumroad.com/l/hufuwk'  // all-access pack
        },
        /* Optional, for later: a Razorpay UPI payment link for Indian
           buyers. Leave '' to hide it. If filled in, a small
           "In India? Pay by UPI" text link appears under the Buy
           button on premium worksheet pages. */
        upiLink: '',             // e.g. 'https://rzp.io/rzp/your-link'
        /* Only used if a grade link above is ever left empty: */
        whatsapp: '',            // e.g. '919876543210' (country code + number, no +)
        supportEmail: ''         // e.g. 'hello@worksheetwonder.site'
    };
    /* ------------------------------------------------------------------ */

    function onReady(fn) {
        if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fn);
        else fn();
    }

    onReady(function () {
        if (!window.WWDatabase || !window.WW) return;
        var DB = window.WWDatabase;
        var CFG = window.WW_FREEMIUM;

        /* ---- Rule: first worksheet of each topic (catalog order) is FREE ---- */
        var freeIdByTopic = {};
        (DB.worksheets || []).forEach(function (w) {
            var t = 't:' + (w.topic || 'misc');
            if (!freeIdByTopic[t]) freeIdByTopic[t] = w.id;
        });
        function isFree(w) {
            return freeIdByTopic['t:' + (w.topic || 'misc')] === w.id;
        }

        function gradeName(w) {
            var g = DB.getGradeBySlug && DB.getGradeBySlug(w.grade);
            return g ? g.name : 'Grade';
        }
        function priceStr() { return CFG.currency + (CFG.packPrice || 149); }

        /* Buy link: grade pack link -> all-access -> default -> WhatsApp -> '#' */
        function payLink(w) {
            var L = CFG.links || {};
            if (w && L[w.grade]) return L[w.grade];
            if (L['all']) return L['all'];
            if (L['default']) return L['default'];
            if (CFG.whatsapp) {
                var msg = w ? ('Hi! I want to buy the ' + gradeName(w) + ' worksheet pack (' + priceStr() + ').')
                            : 'Hi! I want to buy a Worksheet Wonder pack.';
                return 'https://wa.me/' + CFG.whatsapp + '?text=' + encodeURIComponent(msg);
            }
            return '#';
        }

        /* ---- Override listing cards: premium rows get lock + Buy button ---- */
        var origCard = window.WW.worksheetCard;
        window.WW.worksheetCard = function (w) {
            if (isFree(w)) return origCard(w);
            var lvlBadge = window.WW.levelBadge ? window.WW.levelBadge(w.level) : '';
            var detailsUrl = 'worksheet-details.html?id=' + encodeURIComponent(w.id);
            var link = payLink(w);
            var thumb = w.thumb
                ? '<a href="' + detailsUrl + '"><img src="' + w.thumb + '" class="k5-thumb" alt="' +
                  String(w.title).replace(/"/g, '') + '" loading="lazy" onerror="this.style.display=\'none\'"></a>'
                : '';
            return '' +
            '<div class="col-12">' +
                '<div class="k5-listing-row">' +
                    '<div class="flex-grow-1"' + (lvlBadge ? ' style="position:relative;padding-right:92px"' : '') + '>' +
                        (lvlBadge ? '<span style="position:absolute;top:2px;right:0">' + lvlBadge + '</span>' : '') +
                        '<a class="k5-title" href="' + detailsUrl + '">' + w.title + '</a>' +
                        '<div class="k5-meta mt-1">' + w.pages + ' page' + (w.pages > 1 ? 's' : '') +
                            ' &middot; ' + w.topic + ' &middot; <span class="badge bg-dark">🔒 PREMIUM</span></div>' +
                        '<div class="mt-1">' + window.WW.stars(w.rating) +
                            ' <small class="text-muted">' + w.rating.toFixed(1) + '</small></div>' +
                        '<div class="mt-2"><a href="' + detailsUrl +
                            '" class="btn btn-outline-primary btn-sm">View Worksheet</a> ' +
                            '<a href="' + link + '" target="_blank" rel="noopener" class="btn btn-rainbow btn-sm">Buy Pack · ' + priceStr() + '</a></div>' +
                    '</div>' +
                    thumb +
                '</div>' +
            '</div>';
        };

        /* ---- Patch the worksheet details page ---- */
        function patchDetails() {
            var box = document.getElementById('worksheet-details-container');
            if (!box) return;
            var m = location.search.match(/[?&]id=([^&]+)/);
            var w = m && DB.getWorksheetById(decodeURIComponent(m[1]));
            if (!w || isFree(w)) return;   // free worksheets stay as they are

            var link = payLink(w);
            var buyLabel = '🔒 Buy the ' + gradeName(w) + ' Pack · ' + priceStr();

            // Price badge -> premium badge + pack price
            box.querySelectorAll('span.price').forEach(function (el) {
                var s = document.createElement('span');
                s.innerHTML = '<span class="badge bg-dark fs-6">🔒 PREMIUM</span> ' +
                    '<span class="fs-5 fw-bold">' + priceStr() + '</span> ' +
                    '<small class="text-muted">one-time · full ' + gradeName(w) + ' pack</small>';
                el.replaceWith(s);
            });

            // Direct PDF download -> Buy button (answer keys stay free)
            box.querySelectorAll('a.btn-rainbow[download]').forEach(function (a) {
                var b = document.createElement('a');
                b.className = 'btn btn-rainbow btn-lg';
                b.target = '_blank'; b.rel = 'noopener'; b.href = link;
                b.textContent = buyLabel;
                a.replaceWith(b);
            });
            // Old add-to-cart buttons -> Buy button
            box.querySelectorAll('[data-add-to-cart]').forEach(function (btn) {
                var b = document.createElement('a');
                b.className = btn.className.replace('btn-rainbow', 'btn-rainbow');
                b.target = '_blank'; b.rel = 'noopener'; b.href = link;
                b.textContent = buyLabel;
                btn.replaceWith(b);
            });

            // Delivery note under the buttons
            var note = document.createElement('p');
            note.className = 'text-muted mt-3';
            note.innerHTML = '💳 Pay securely on Gumroad — instant download of the complete ' + gradeName(w) +
                ' pack right after payment.';
            var btnRow = box.querySelector('.d-flex.gap-3.flex-wrap');
            if (btnRow) btnRow.after(note);

            // Optional UPI text link (only when upiLink is filled in)
            if (CFG.upiLink) {
                var upi = document.createElement('p');
                upi.className = 'mt-1';
                upi.innerHTML = '<small>In India? <a href="' + CFG.upiLink +
                    '" target="_blank" rel="noopener">Pay by UPI</a> instead.</small>';
                note.after(upi);
            }
        }

        // worksheet-page.js registers its own DOMContentLoaded handler first,
        // so this file (loaded after it) patches the already-rendered page.
        patchDetails();

        /* Helpers other scripts/pages can use */
        window.WW.isFreeWorksheet = isFree;
        window.WW.payLinkFor = payLink;
    });
})();
