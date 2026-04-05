export function renderProducts(products, gridEl, onAdd) {
  gridEl.innerHTML = products.map(p => `
    <div class="col-12 col-md-4">
      <div class="card h-100 shadow-sm lift">
        <img src="${p.img}" class="card-img-top img-fluid" alt="${p.name}">
        <div class="card-body d-flex flex-column">
          <div class="d-flex justify-content-between align-items-start gap-2">
            <h3 class="h5 card-title mb-1">${p.name}</h3>
            <span class="badge text-bg-dark">${p.category}</span>
          </div>
          <p class="card-text text-muted small mb-3">${p.desc}</p>

          <div class="mt-auto d-flex justify-content-between align-items-center">
            <strong>$${p.price.toFixed(2)}</strong>
            <button class="btn btn-primary" data-add="${p.id}">Agregar</button>
          </div>
        </div>
      </div>
    </div>
  `).join("");

  gridEl.querySelectorAll("[data-add]").forEach(btn => {
    btn.addEventListener("click", () => onAdd(btn.getAttribute("data-add")));
  });
}

export function renderCart(cart, itemsEl, countEl, totalEl) {
  const count = cart.count();
  countEl.textContent = count;

  if (count === 0) {
    itemsEl.textContent = "No hay productos aún.";
    totalEl.textContent = "0.00";
    return;
  }

  itemsEl.innerHTML = cart.items.map(i => `
    <div class="d-flex justify-content-between">
      <span>${i.qty} × ${i.product.name}</span>
      <span>$${(i.product.price * i.qty).toFixed(2)}</span>
    </div>
  `).join("");

  totalEl.textContent = cart.total().toFixed(2);
}
