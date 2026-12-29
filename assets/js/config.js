/* ==========================================================================
   PETRO BARAKA — runtime configuration (edit this file to go live)
   --------------------------------------------------------------------------
   formEndpoint
     Leave empty ("")  -> the contact form runs in DEMO mode: fields are
                          validated, then a simulated success message explains
                          that nothing was actually sent.
     Set a URL         -> the form POSTs a JSON payload
                          { name, email, phone, company, subject, message,
                            consent, lang, page, _subject }
                          to that URL. Works with Formspree
                          (https://formspree.io/f/xxxxxxx), Basin, Getform,
                          a serverless function, or your own API.
                          The request expects an HTTP 2xx response.
   formMethod
     HTTP method used for formEndpoint ("POST" by default).
   demoDelay
     Milliseconds the demo success message waits before appearing (default 800).
   ========================================================================== */
window.PB_CONFIG = {
  formEndpoint: "",
  formMethod: "POST",
  demoDelay: 800
};
