document.addEventListener('DOMContentLoaded', function () {
  // Keep mobile navbar closing after clicking link
  document.querySelectorAll('.navbar-collapse .nav-link').forEach(function(link){
    link.addEventListener('click', function(){
      var collapse = document.querySelector('.navbar-collapse');
      if (collapse.classList.contains('show')) {
        new bootstrap.Collapse(collapse).hide();
      }
    });
  });
});