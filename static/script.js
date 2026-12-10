// Small client-side enhancement: search table rows. Attendance logic is in Python.
const searchInput = document.getElementById("searchInput");
const table = document.getElementById("attendanceTable");
const noResults = document.getElementById("noResults");

if (searchInput && table) {
  searchInput.addEventListener("input", function () {
    const query = this.value.toLowerCase().trim();
    const rows = table.querySelectorAll("tbody tr");
    let visibleCount = 0;
    rows.forEach((row) => {
      if (row.querySelectorAll("td").length === 1) return;
      const matches = row.innerText.toLowerCase().includes(query);
      row.style.display = matches ? "" : "none";
      if (matches) visibleCount++;
    });
    if (noResults) noResults.classList.toggle("hidden", visibleCount !== 0 || query === "");
  });
}
