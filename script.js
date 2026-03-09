function startDetection() {
    fetch('/start')
    .then(response => response.json())
    .then(data => {
        alert(data.message);
    });
}