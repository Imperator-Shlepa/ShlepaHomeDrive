async function get_files() {
    const response = await fetch('/api/files');
    const files = await response.json();

    const grid = document.getElementById('file-grid');

    for (const file of files) {
        const card = document.createElement('div');
        card.className = 'file-card';
        card.textContent = file.name;
        grid.append(card);
        if (/\.(png|jpe?g)$/i.test(file.name)) {
            const img = document.createElement('img');
            img.src = `/files/${encodeURIComponent(file.name)}`;
            img.alt = file.name;
            img.style.maxWidth = '100%';
            card.append(img);
        }
    }
}

get_files();