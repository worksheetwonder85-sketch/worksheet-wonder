/* Worksheet Wonder — core/payment-gateway.js
   DISABLED 30 Nov 2026: the old demo checkout pretended to take payment
   and never did anything. Nothing on the site calls this file now.
   Do not re-enable it — real payment happens in the store (Payhip /
   Gumroad), never on this site. */
(function (global) {
    'use strict';
    global.PaymentGateway = {
        checkout: function (items) {
            if (global.Logger) global.Logger.warn('PaymentGateway.checkout is disabled — no checkout on this site.');
            return Promise.reject(new Error('Checkout is disabled on this site. Buy from the store instead.'));
        }
    };
})(window);
