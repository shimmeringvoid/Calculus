/* Settings for the course pages.

   Live graphs.  Some figures can be swapped for a live Desmos graph with sliders.
   That needs an API key of your own, which Desmos issues at
   https://www.desmos.com/my-api .  Paste it between the quotes below and a button
   "Explore this graph live" appears under each such figure.  With no key the
   buttons do not appear, and the drawn figures are complete without them.

   3-D figures.  The still pictures of the 3-D lab figures can be turned into
   live ones; the library that draws them is fetched from plotlyUrl on request. */
window.CALCULUS_SITE = {
  desmosApiKey: "",
  desmosApiVersion: "v1.11",
  plotlyUrl: "https://cdn.plot.ly/plotly-4.4.0.min.js"
};
