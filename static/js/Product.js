export default class Product {
  constructor({ id, name, category, price, img, desc }) {
    this.id = id;
    this.name = name;
    this.category = category; // "Chocolate" | "Vino"
    this.price = price;
    this.img = img;
    this.desc = desc;
  }
}
