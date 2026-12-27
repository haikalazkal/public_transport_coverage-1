const layoutBase = {
    paper_bgcolor: "white",
    plot_bgcolor: "white",
    font: { family: "Arial", color: "#0f172a" },
    margin: { l: 50, r: 20, t: 45, b: 45 }
};

async function loadFilters() {
    const response = await fetch("/api/filters");
    const data = await response.json();

    const wilayah = document.getElementById("wilayah");

    data.wilayah.forEach(item => {
        const option = document.createElement("option");
        option.value = item;
        option.textContent = item;
        wilayah.appendChild(option);
    });
}

function getParams() {
    const params = new URLSearchParams();
    params.set("radius", document.getElementById("radius").value);
    params.set("wilayah", document.getElementById("wilayah").value);
    params.set("status", document.getElementById("status").value);
    params.set("min_frequency", document.getElementById("min-frequency").value || 0);
    return params.toString();
}

function statusClass(status) {
    if (status === "Cakupan Tinggi") return "badge badge-green";
    if (status === "Cakupan Sedang") return "badge badge-yellow";
    if (status === "Cakupan Rendah") return "badge badge-blue";
    return "badge badge-red";
}

function drawCoverageMap(data) {
    const geo = JSON.parse(data.geojson);

    const trace = {
        type: "choroplethmap",
        geojson: geo,
        locations: geo.features.map(f => f.properties.wilayah),
        z: geo.features.map(f => f.properties.persentase_cakupan),
        featureidkey: "properties.wilayah",
        colorscale: [
            [0, "#fee2e2"],
            [0.5, "#fef3c7"],
            [1, "#dcfce7"]
        ],
        colorbar: { title: "Cakupan %" },
        marker: { line: { width: 0.7, color: "white" } }
    };

    Plotly.newPlot("coverage-map", [trace], {
        ...layoutBase,
        map: {
            style: "open-street-map",
            center: { lat: -6.72, lon: 108.55 },
            zoom: 10
        },
        margin: { l: 0, r: 0, t: 10, b: 0 }
    }, { responsive: true });
}

function drawHalteMap(data) {
    const trace = {
        type: "scattermap",
        mode: "markers",
        lat: data.halte.map(x => x.latitude),
        lon: data.halte.map(x => x.longitude),
        text: data.halte.map(x => `${x.nama}<br>ID: ${x.halte_id}`),
        hovertemplate: "%{text}<extra></extra>",
        marker: { size: 9 }
    };

    Plotly.newPlot("halte-map", [trace], {
        ...layoutBase,
        map: {
            style: "open-street-map",
            center: { lat: -6.72, lon: 108.55 },
            zoom: 10
        },
        margin: { l: 0, r: 0, t: 10, b: 0 }
    }, { responsive: true });
}

function drawBar(data) {
    const sorted = [...data.coverage].sort(
        (a, b) => b.persentase_cakupan - a.persentase_cakupan
    );

    const trace = {
        type: "bar",
        x: sorted.map(x => x.wilayah),
        y: sorted.map(x => x.persentase_cakupan),
        text: sorted.map(x => `${Number(x.persentase_cakupan).toFixed(1)}%`),
        textposition: "auto"
    };

    Plotly.newPlot("coverage-bar", [trace], {
        ...layoutBase,
        title: "Persentase Luas Terlayani",
        xaxis: { title: "Wilayah" },
        yaxis: { title: "Cakupan (%)", range: [0, 100] }
    }, { responsive: true });
}

function drawHistogram(data) {
    const trace = {
        type: "histogram",
        x: data.coverage.map(x => x.persentase_cakupan),
        nbinsx: 10
    };

    Plotly.newPlot("coverage-histogram", [trace], {
        ...layoutBase,
        title: "Distribusi Cakupan Wilayah",
        xaxis: { title: "Cakupan (%)" },
        yaxis: { title: "Jumlah Wilayah" }
    }, { responsive: true });
}

function drawRouteMap(data) {
    const geo = data.routes_geojson;
    const traces = [];

    geo.features.forEach(feature => {
        const coords = feature.geometry.coordinates;

        if (feature.geometry.type === "LineString") {
            traces.push({
                type: "scattermap",
                mode: "lines",
                lat: coords.map(c => c[1]),
                lon: coords.map(c => c[0]),
                text: feature.properties.nama_rute || feature.properties.rute_id,
                line: { width: 4 },
                hovertemplate: "%{text}<extra></extra>"
            });
        }
    });

    Plotly.newPlot("route-map", traces, {
        ...layoutBase,
        map: {
            style: "open-street-map",
            center: { lat: -6.72, lon: 108.55 },
            zoom: 10
        },
        margin: { l: 0, r: 0, t: 10, b: 0 }
    }, { responsive: true });
}

function renderTable(data) {
    const tbody = document.getElementById("coverage-table");
    tbody.innerHTML = "";

    const sorted = [...data.coverage].sort(
        (a, b) => a.persentase_cakupan - b.persentase_cakupan
    );

    sorted.forEach(row => {
        const tr = document.createElement("tr");

        tr.innerHTML = `
            <td>${row.wilayah}</td>
            <td>${Number(row.jumlah_penduduk || 0).toLocaleString("id-ID")}</td>
            <td>${Number(row.luas_wilayah || 0).toLocaleString("id-ID", {maximumFractionDigits: 0})} m²</td>
            <td>${Number(row.luas_terlayani || 0).toLocaleString("id-ID", {maximumFractionDigits: 0})} m²</td>
            <td><strong>${Number(row.persentase_cakupan).toFixed(2)}%</strong></td>
            <td>${Number(row.frekuensi || 0).toLocaleString("id-ID")}</td>
            <td><span class="${statusClass(row.status)}">${row.status}</span></td>
        `;

        tbody.appendChild(tr);
    });
}

async function loadDashboard() {
    const response = await fetch(`/api/dashboard?${getParams()}`);
    const data = await response.json();

    document.getElementById("kpi-halte").textContent =
        Number(data.kpi.jumlah_halte).toLocaleString("id-ID");

    document.getElementById("kpi-coverage").textContent =
        `${Number(data.kpi.persentase_luas_terlayani).toFixed(2)}%`;

    document.getElementById("kpi-frequency").textContent =
        Number(data.kpi.frekuensi).toLocaleString("id-ID");

    document.getElementById("kpi-gap").textContent =
        Number(data.kpi.wilayah_tidak_terlayani).toLocaleString("id-ID");

    drawCoverageMap(data);
    drawHalteMap(data);
    drawBar(data);
    drawHistogram(data);
    drawRouteMap(data);
    renderTable(data);
}

document.addEventListener("DOMContentLoaded", async () => {
    await loadFilters();
    await loadDashboard();

    document.getElementById("apply-filter").addEventListener("click", loadDashboard);
});
