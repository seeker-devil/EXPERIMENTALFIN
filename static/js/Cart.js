export default class Cart {
  constructor() {
    this.items = []; // {product, qty}
  }

  add(product) {
    const found = this.items.find(i => i.product.id === product.id);
    if (found) found.qty += 1;
    else this.items.push({ product, qty: 1 });
  }

  clear() {
    this.items = [];
  }

  count() {
    return this.items.reduce((acc, i) => acc + i.qty, 0);
  }

  total() {
    const sum = this.items.reduce((acc, i) => acc + (i.product.price * i.qty), 0);
    return Math.round(sum * 100) / 100;
  }
}
