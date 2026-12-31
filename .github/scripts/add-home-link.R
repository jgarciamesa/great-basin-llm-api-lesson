add_home_link <- function(template = system.file(
  "pkgdown", "templates", "navbar.html", package = "varnish", mustWork = TRUE
)) {
  lines <- readLines(template, encoding = "UTF-8")
  if (any(grepl('id="accordion-home-link"', lines, fixed = TRUE))) {
    return(invisible(NULL))
  }

  episodes <- which(grepl('id="accordion-chapters-toggle"', lines, fixed = TRUE))
  if (length(episodes) != 1L) {
    stop("Expected one Episodes group in the Varnish sidebar template: ", template)
  }

  link <- paste0(
    '              <a class="d-block px-3 py-3 fs-6 fw-semibold ',
    'link-body-emphasis text-decoration-none" ',
    'href="{{#site}}{{root}}{{/site}}{{#instructor}}instructor/{{/instructor}}home.html">HOME</a>'
  )
  home <- c(
    '          <div class="accordion accordion-flush" id="accordion-home-link">',
    '            <div class="accordion-item">',
    '              <h2 class="accordion-header">',
    link,
    '              </h2>',
    '            </div>',
    '          </div>'
  )
  writeLines(append(lines, home, after = episodes - 1L), template, useBytes = TRUE)
}

if (sys.nframe() == 0L) {
  add_home_link()
}
