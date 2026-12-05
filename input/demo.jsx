// line comment
import React, { useState } from "react";

/**
 * A greeter.
 * @param {string} name
 */
export default class Greeter extends React.Component {
  constructor(props) {
    super(props);
    this.state = { count: 0, items: [1, 2, 3], ok: true, nil: null };
    const re = /ab+c/gi;
    const tpl = `hello ${this.props.name} ${count + 1}`;
  }

  async load() {
    const res = await fetch(`/api/${this.id}?x=1`);
    return res?.json() ?? {};
  }

  render() {
    const { count } = this.state;
    const fn = (x) => x * 2;
    return (
      <div className="greeter" onClick={() => this.setState({ count: count + 1 })}>
        Hello {this.props.name || "world"}: {fn(count)}
      </div>
    );
  }
}

const arrow = async (a, b = 2) => {
  for (let i = 0; i < a; i++) {
    if (i % 2 === 0) continue;
    console.log(`i=${i}`, b);
  }
  try {
    await Promise.all([1, 2].map((n) => n * 2));
  } catch (err) {
    console.error(err);
  } finally {
    // done
  }
};

function* gen() {
  yield 1;
  yield* other();
}

const { a, b: alias, ...rest } = obj;
const [first, ...others] = arr;
const opt = obj?.a?.[0] ?? defaultValue;
const regex = /[a-z]+/g;
const flag = !opt && true || false;
let total = 0x1F + 1e3 + .5;
total += users.filter((u) => u.active).length;
