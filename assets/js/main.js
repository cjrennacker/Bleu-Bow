/* Mark photo slots that have a real image; show the placeholder label otherwise. */
document.querySelectorAll(".photo img").forEach(function (img) {
  var fig = img.closest(".photo");
  function ok() { fig.classList.add("has-img"); }
  function bad() { img.remove(); }
  if (img.complete) { img.naturalWidth ? ok() : bad(); }
  else { img.addEventListener("load", ok); img.addEventListener("error", bad); }
});
