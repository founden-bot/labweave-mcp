# Labweave R client: turn AI findings into wet-lab validation plans and query US/EU lab prices.
# Works with standard CRAN packages (httr2 + jsonlite). No API key required.
# Interactive web planner: https://labweave.co/labs/plan
# Self-serve Pro ($19/mo) & Lab Team ($59/mo) plans for saved plans and Word/CSV exports: https://labweave.co/pricing#plans

library(httr2)
library(jsonlite)

labweave_plan <- function(brief, base_url = "https://labweave.co") {
  stopifnot(is.character(brief), nchar(trimws(brief)) >= 15)
  resp <- request(paste0(sub("/+$", "", base_url), "/api/plan")) |>
    req_headers("Content-Type" = "application/json", "User-Agent" = "labweave-r/0.1.0") |>
    req_body_json(list(brief = trimws(brief))) |>
    req_perform()
  body <- resp_body_json(resp, simplifyVector = TRUE)
  if (!identical(body$state, "ok")) {
    stop(body$message %||% "Labweave could not build a validation plan.")
  }
  body$plan
}

labweave_mcp <- function(tool_name, arguments, base_url = "https://labweave.co") {
  resp <- request(paste0(sub("/+$", "", base_url), "/api/mcp")) |>
    req_headers("Content-Type" = "application/json", "Accept" = "application/json, text/event-stream") |>
    req_body_json(list(
      jsonrpc = "2.0",
      id = 1L,
      method = "tools/call",
      params = list(name = tool_name, arguments = arguments)
    )) |>
    req_perform()
  raw <- resp_body_string(resp)
  lines <- strsplit(raw, "\n", fixed = FALSE)[[1]]
  data_lines <- sub("^data:\s*", "", grep("^data:", lines, value = TRUE))
  payload <- if (length(data_lines) > 0) tail(data_lines, 1) else raw
  parsed <- fromJSON(payload, simplifyVector = TRUE)
  fromJSON(parsed$result$content$text[[1]], simplifyVector = TRUE)
}

# Example usage:
# plan <- labweave_plan("RNA-seq suggests gene X drives MEK inhibitor resistance in melanoma lines. We want causal wet-lab validation.")
# print(plan$steps[, c("title", "serviceTitle", "labsText")])
# rna_prices <- labweave_mcp("compare_lab_prices", list(kind = "Bulk RNA-seq", place = "US"))
