/** Adds the shared site header to pages that keep their own layout and footer. */
var ROOT_PATH = document.currentScript.src.replace(/assets\/js\/header-loader\.js.*$/, '');
document.addEventListener('DOMContentLoaded', function () {
    fetch(ROOT_PATH + 'assets/shared/header.html?v=20261224-3')
        .then(r => {
            if (!r.ok) throw new Error('Failed to fetch header');
            return r.text();
        })
        .then(text => {
            const box = document.createElement('div');
            box.innerHTML = text.replace(/\{\{ROOT_PATH\}\}|\{\{HOME_HREF\}\}/g, ROOT_PATH);
            document.body.insertBefore(box.querySelector('.sh'), document.body.firstChild);
            ['navigation.js', 'site-app.js'].forEach(name => {
                const script = document.createElement('script');
                script.src = ROOT_PATH + 'assets/js/' + name + '?v=20261224-3';
                document.body.appendChild(script);
            });
        })
        .catch(error => console.error('Error loading header:', error));
});
