const whatsappNumber = "526692253073";

const products = [
    {
        name: "Blazer Nazarena",
        price: "$64",
        description: "Blazer de estructura suave con una caída elegante para elevar cualquier look de diario.",
        sizes: ["S", "M", "L", "XL"],
        palette: "linear-gradient(180deg, #efe2d2 0%, #bba17f 100%)",
        badge: "Beige insignia"
    },
    {
        name: "Pantalón Maison",
        price: "$78",
        description: "Pantalón de corte sastre con silueta fluida para un estilo refinado de día y noche.",
        sizes: ["30", "32", "34", "36"],
        palette: "linear-gradient(180deg, #d8c7b2 0%, #9a8263 100%)",
        badge: "Sastrería suave"
    },
    {
        name: "Blusa Seda Marfil",
        price: "$42",
        description: "Blusa ligera en tono marfil que refleja la suavidad y elegancia de Maison Nazarena.",
        sizes: ["S", "M", "L"],
        palette: "linear-gradient(180deg, #f9f4ee 0%, #d9c3a6 100%)",
        badge: "Marfil luminoso"
    },
    {
        name: "Falda Nazarena",
        price: "$71",
        description: "Falda de movimiento fluido y detalles sutiles para una silueta delicada y femenina.",
        sizes: ["30", "32", "34"],
        palette: "linear-gradient(180deg, #ddd0bf 0%, #a99276 100%)",
        badge: "Caída fluida"
    },
    {
        name: "Vestido Carbón",
        price: "$69",
        description: "Vestido en tono carbón que lleva el contraste oscuro del logotipo a la colección.",
        sizes: ["M", "L", "XL"],
        palette: "linear-gradient(180deg, #70665e 0%, #272727 100%)",
        badge: "Contraste oscuro"
    },
    {
        name: "Conjunto Dorado Suave",
        price: "$92",
        description: "Conjunto coordinado con detalles dorados suaves para una sensación de lujo discreto.",
        sizes: ["S", "M", "L", "XL"],
        palette: "linear-gradient(180deg, #efe2d2 0%, #c0a684 100%)",
        badge: "Dorado tenue"
    }
];

function createWhatsAppLink(message) {
    return `https://wa.me/${whatsappNumber}?text=${encodeURIComponent(message)}`;
}

function renderProducts() {
    const grid = document.getElementById("product-grid");

    products.forEach((product, index) => {
        const card = document.createElement("article");
        card.className = "product-card fade-up";
        card.style.animationDelay = `${index * 90}ms`;

        const message = `Hola, me interesa ${product.name}. ¿Me compartes las tallas disponibles y los detalles de entrega?`;

        card.innerHTML = `
            <div class="product-visual" style="background: ${product.palette};">
                <span class="visual-badge">${product.badge}</span>
            </div>
            <div class="product-body">
                <div class="product-header">
                    <div>
                        <h3>${product.name}</h3>
                    </div>
                    <span class="price">${product.price}</span>
                </div>
                <p>${product.description}</p>
                <div class="size-list">
                    ${product.sizes.map((size) => `<span class="size-chip">${size}</span>`).join("")}
                </div>
                <a class="button button-primary" href="${createWhatsAppLink(message)}" target="_blank" rel="noreferrer">
                    Pedir por WhatsApp
                </a>
            </div>
        `;

        grid.appendChild(card);
    });
}

function wireStaticButtons() {
    const genericMessage = "Hola, quiero hacer un pedido en Maison Nazarena. ¿Me ayudas a elegir las prendas ideales?";
    const whatsappLink = createWhatsAppLink(genericMessage);
    const buttonIds = ["hero-whatsapp", "footer-whatsapp", "floating-whatsapp"];

    buttonIds.forEach((buttonId) => {
        const button = document.getElementById(buttonId);

        if (button) {
            button.href = whatsappLink;
            button.target = "_blank";
            button.rel = "noreferrer";
        }
    });
}

renderProducts();
wireStaticButtons();