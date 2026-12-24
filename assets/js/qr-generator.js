/**
 * Make QR Generator — private, browser-only QR creation
 */
(function () {
    'use strict';

    function initQRGenerator() {
        const generateBtn = document.getElementById('generate-btn');
        const downloadBtn = document.getElementById('download-btn');
        const qrcodeContainer = document.getElementById('qrcode-container');
        const qrcode = document.getElementById('qrcode');

        if (!generateBtn || !downloadBtn || !qrcode || typeof QRCodeStyling === 'undefined') return;

        let resultCanvas = null;
        let logoDataUrl = '';
        let livePreviewTimer = null;
        let generationToken = 0;
        const placeholderTemplate = qrcode.firstElementChild
            ? qrcode.firstElementChild.cloneNode(true)
            : null;

        const message = document.createElement('p');
        message.className = 'qr-message';
        message.setAttribute('role', 'alert');
        message.hidden = true;
        qrcodeContainer.after(message);

        function showMessage(text) {
            message.textContent = text;
            message.hidden = !text;
        }

        // The QR library keeps only the low byte of each character, so pass UTF-8 bytes.
        function toUtf8Bytes(text) {
            return Array.from(new TextEncoder().encode(text), byte => String.fromCharCode(byte)).join('');
        }

        function resetGeneratedResult() {
            generationToken += 1;
            resultCanvas = null;
            showMessage('');
            qrcode.replaceChildren();
            if (placeholderTemplate) qrcode.appendChild(placeholderTemplate.cloneNode(true));
            qrcodeContainer.classList.remove('hidden');
            downloadBtn.disabled = true;
        }

        function escapeQrText(value) {
            return String(value).replace(/([\\;,":])/g, '\\$1');
        }

        function getQrContent() {
            const activeTab = document.querySelector('.tab-content.active');
            if (!activeTab) return '';

            switch (activeTab.id) {
                case 'tab-text':
                    return document.getElementById('text-input').value.trim();
                case 'tab-url':
                    return document.getElementById('url-input').value.trim();
                case 'tab-vcard': {
                    const name = document.getElementById('vcard-name').value.trim();
                    const org = document.getElementById('vcard-org').value.trim();
                    const phone = document.getElementById('vcard-phone').value.trim();
                    const email = document.getElementById('vcard-email').value.trim();
                    const url = document.getElementById('vcard-url').value.trim();
                    const address = document.getElementById('vcard-address').value.trim();
                    if (!name && !phone && !email) return '';
                    const fields = ['BEGIN:VCARD', 'VERSION:3.0'];
                    if (name) fields.push(`FN:${escapeQrText(name)}`, `N:${escapeQrText(name)}`);
                    if (org) fields.push(`ORG:${escapeQrText(org)}`);
                    if (phone) fields.push(`TEL:${escapeQrText(phone)}`);
                    if (email) fields.push(`EMAIL:${escapeQrText(email)}`);
                    if (url) fields.push(`URL:${url}`);
                    if (address) fields.push(`ADR:;;${escapeQrText(address)};;;`);
                    fields.push('END:VCARD');
                    return fields.join('\n');
                }
                case 'tab-email': {
                    const to = document.getElementById('email-to').value.trim();
                    const subject = document.getElementById('email-subject').value.trim();
                    const body = document.getElementById('email-body').value.trim();
                    if (!to) return '';
                    // Mail apps show the "+" that URLSearchParams uses for spaces, so encode as %20.
                    const params = [];
                    if (subject) params.push(`subject=${encodeURIComponent(subject)}`);
                    if (body) params.push(`body=${encodeURIComponent(body)}`);
                    return `mailto:${to}${params.length ? `?${params.join('&')}` : ''}`;
                }
                case 'tab-sms': {
                    const phone = document.getElementById('sms-phone').value.replace(/[^\d+]/g, '');
                    const message = document.getElementById('sms-message').value.trim();
                    if (!phone) return '';
                    return `sms:${phone}${message ? `?body=${encodeURIComponent(message)}` : ''}`;
                }
                case 'tab-wifi': {
                    const ssid = document.getElementById('wifi-ssid').value.trim();
                    const password = document.getElementById('wifi-password').value;
                    const encryption = document.getElementById('wifi-encryption').value;
                    const hidden = document.getElementById('wifi-hidden').checked;
                    if (!ssid) return '';
                    return [
                        'WIFI:',
                        encryption !== 'nopass' ? `T:${encryption};` : '',
                        `S:${escapeQrText(ssid)};`,
                        encryption !== 'nopass' ? `P:${escapeQrText(password)};` : '',
                        hidden ? 'H:true;' : '',
                        ';'
                    ].join('');
                }
                default:
                    return '';
            }
        }

        function getDesignOptions() {
            return {
                size: Number.parseInt(document.getElementById('qr-size').value, 10),
                foreground: document.getElementById('qr-foreground').value,
                background: document.getElementById('qr-background').value,
                frameColor: document.getElementById('frame-color').value,
                frameStyle: document.getElementById('frame-style').value,
                shape: document.getElementById('qr-shape').value,
                errorLevel: document.getElementById('error-level').value,
                caption: document.getElementById('qr-caption').value.trim()
            };
        }

        // Draw the code, frame and caption on one canvas. It is both the preview and the download.
        async function renderQr(content) {
            if (!content) return;
            const token = ++generationToken;
            const options = getDesignOptions();
            try {
                const qr = new QRCodeStyling({
                    width: options.size,
                    height: options.size,
                    type: 'canvas',
                    data: toUtf8Bytes(content),
                    image: logoDataUrl || undefined,
                    margin: Math.round(options.size * 0.08),
                    qrOptions: {
                        errorCorrectionLevel: logoDataUrl ? 'H' : options.errorLevel
                    },
                    dotsOptions: {
                        color: options.foreground,
                        type: options.shape
                    },
                    cornersSquareOptions: {
                        color: options.foreground,
                        type: options.shape === 'dots' ? 'extra-rounded' : 'square'
                    },
                    cornersDotOptions: {
                        color: options.foreground,
                        type: options.shape === 'square' ? 'square' : 'dot'
                    },
                    backgroundOptions: {
                        color: options.background
                    },
                    imageOptions: {
                        hideBackgroundDots: true,
                        imageSize: 0.32,
                        margin: Math.round(options.size * 0.02),
                        crossOrigin: 'anonymous',
                        saveAsBlob: true
                    }
                });
                const bitmap = await createImageBitmap(await qr.getRawData('png'));
                if (token !== generationToken) return;
                const canvas = composeImage(bitmap, options);
                bitmap.close();
                canvas.className = 'qr-styled-code';
                canvas.setAttribute('role', 'img');
                canvas.setAttribute('aria-label', 'QR code preview');
                qrcode.replaceChildren(canvas);
                resultCanvas = canvas;
                downloadBtn.disabled = false;
            } catch (error) {
                if (token !== generationToken) return;
                console.error('Unable to create QR code:', error);
                showMessage(/overflow/i.test(String(error && error.message || error))
                    ? 'This is too much content for one QR code. Shorten it, or choose Low (L) error correction and remove the logo.'
                    : 'The QR code could not be created. Check your content and logo, then try again.');
            }
        }

        function framePadding(options) {
            const line = frameLineWidth(options);
            if (options.frameStyle === 'none') return 0;
            // The circle must go around the corners of the square code.
            if (options.frameStyle === 'style-2') {
                return Math.ceil(options.size * (Math.SQRT2 - 1) / 2 + line + 2);
            }
            return Math.ceil(line * (options.frameStyle === 'style-5' ? 3 : 1.5)) + 2;
        }

        function frameLineWidth(options) {
            return Math.max(4, Math.round(options.size / 40));
        }

        function composeImage(bitmap, options) {
            const padding = framePadding(options);
            const fontSize = Math.max(16, Math.round(options.size / 15));
            const captionHeight = options.caption ? Math.round(fontSize * 2) : 0;
            const canvas = document.createElement('canvas');
            canvas.width = bitmap.width + padding * 2;
            canvas.height = bitmap.height + padding * 2 + captionHeight;
            const context = canvas.getContext('2d');
            context.fillStyle = options.background;
            context.fillRect(0, 0, canvas.width, canvas.height);
            context.drawImage(bitmap, padding, padding);
            drawFrame(context, options, canvas.width, canvas.height - captionHeight);
            if (options.caption) {
                context.fillStyle = options.frameColor;
                context.font = `700 ${fontSize}px Arial`;
                context.textAlign = 'center';
                context.textBaseline = 'middle';
                context.fillText(
                    options.caption,
                    canvas.width / 2,
                    canvas.height - captionHeight / 2,
                    canvas.width - fontSize
                );
            }
            return canvas;
        }

        function generateCurrentQr() {
            renderQr(getQrContent());
        }

        function scheduleLivePreview() {
            window.clearTimeout(livePreviewTimer);
            if (!getQrContent()) return;
            livePreviewTimer = window.setTimeout(generateCurrentQr, 300);
        }

        generateBtn.addEventListener('click', generateCurrentQr);

        document.querySelectorAll('.tab-btn[data-target]').forEach(button => {
            button.addEventListener('click', function () {
                resetGeneratedResult();
                window.setTimeout(scheduleLivePreview, 0);
            });
        });

        document.querySelectorAll('.qr-builder-editor input, .qr-builder-editor textarea, .qr-builder-editor select')
            .forEach(input => {
                ['input', 'change'].forEach(eventName => {
                    input.addEventListener(eventName, function () {
                        resetGeneratedResult();
                        scheduleLivePreview();
                    });
                });
            });

        const logoUpload = document.getElementById('logo-upload');
        logoUpload.addEventListener('change', function () {
            const file = this.files[0];
            if (!file) {
                logoDataUrl = '';
                scheduleLivePreview();
                return;
            }
            if (!file.type.startsWith('image/') || file.size > 2 * 1024 * 1024) {
                alert('Please choose a PNG, JPG, or SVG logo smaller than 2 MB.');
                this.value = '';
                logoDataUrl = '';
                scheduleLivePreview();
                return;
            }
            const reader = new FileReader();
            reader.onload = event => {
                logoDataUrl = event.target.result;
                document.getElementById('error-level').value = 'H';
                resetGeneratedResult();
                scheduleLivePreview();
            };
            reader.readAsDataURL(file);
        });

        downloadBtn.addEventListener('click', function () {
            if (!resultCanvas) return;
            const link = document.createElement('a');
            link.download = 'qr-code.png';
            link.href = resultCanvas.toDataURL('image/png');
            document.body.append(link);
            link.click();
            link.remove();
        });

        function drawFrame(context, options, width, height) {
            if (options.frameStyle === 'none') return;
            context.strokeStyle = options.frameColor;
            context.lineWidth = frameLineWidth(options);
            const inset = context.lineWidth / 2 + 2;
            const frameWidth = width - inset * 2;
            const frameHeight = height - inset * 2;

            if (options.frameStyle === 'style-2') {
                context.beginPath();
                context.ellipse(width / 2, height / 2, frameWidth / 2, frameHeight / 2, 0, 0, Math.PI * 2);
                context.stroke();
            } else if (options.frameStyle === 'style-4') {
                context.setLineDash([context.lineWidth * 2.5, context.lineWidth * 2]);
                context.strokeRect(inset, inset, frameWidth, frameHeight);
                context.setLineDash([]);
            } else if (options.frameStyle === 'style-5') {
                context.strokeRect(inset, inset, frameWidth, frameHeight);
                const inner = inset + context.lineWidth * 1.5;
                context.strokeRect(inner, inner, width - inner * 2, height - inner * 2);
            } else if (options.frameStyle === 'style-3') {
                const length = Math.max(24, options.size * 0.15);
                const x2 = width - inset;
                const y2 = height - inset;
                [[inset, inset, 1, 1], [x2, inset, -1, 1], [inset, y2, 1, -1], [x2, y2, -1, -1]]
                    .forEach(([x, y, dx, dy]) => {
                        context.beginPath();
                        context.moveTo(x, y + dy * length);
                        context.lineTo(x, y);
                        context.lineTo(x + dx * length, y);
                        context.stroke();
                    });
            } else {
                context.strokeRect(inset, inset, frameWidth, frameHeight);
            }
        }
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initQRGenerator);
    } else {
        initQRGenerator();
    }
})();
