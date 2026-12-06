# Beyond the definition

[Tiếng Việt](README.vi.md) · [Back to project](../README.md)

## 1. Why do message queues help a busy service?

**Definition-first:** A message queue stores work so another component can process it later.

**Mental-model-first:**

### Imagine ordering coffee

Six customers arrive at once, but the barista can make only two cups a minute.

If the cashier had to wait for the first customer's coffee to be ready before taking the next order, everyone else would have to wait just to order.

Instead, the cashier takes all six orders, passes the order slips to the barista and lets the customers know their orders have been received.

The barista picks up the slips and makes the drinks.

![The cashier accepts six orders; the waiting line decreases from six to four, two and zero as the barista makes two cups per minute.](../assets/visuals/example-queue-en.svg)

After one minute, two drinks are ready and four orders are waiting. After three minutes, all six are ready (assuming no new orders).

### Computers can do the same thing

When you place an order on a website, the site can save your request in a queue, acknowledge receipt and let another program handle later work, such as sending a confirmation email.

That waiting list of requests is a **message queue**. Being able to continue without waiting for the work to finish is the idea behind asynchronous processing.

**The coffee shop does not make coffee faster. The website does not magically gain processing capacity. The difference is that accepting a request does not have to wait for processing to finish.**

The system can still become overloaded if work arrives faster than it can be processed for a long time. Acknowledging an order is not the same as completing it.

**Try reasoning:** If three new customers order every minute but the barista can make only two drinks, what happens to the waiting slips?

## 2. How can a heat pump deliver more heat than the electrical energy it uses?

**Definition-first:** A heat pump uses energy to move heat from a colder place to a warmer place.

**Mental-model-first:**

### Think about your refrigerator

You may have noticed that the back of a refrigerator feels warm while the food inside stays cold.

A refrigerator does not simply create a cold space. It removes heat from inside the cabinet and releases it outside. Electricity helps the machine move that heat.

Now imagine a device that works on a similar principle, but whose goal is to bring heat from outdoors into your home. That is a heat pump in heating mode.

### But where does heat come from when it is cold outside?

Cold does not mean there is no thermal energy. Even in cold air, molecules are moving and have energy.

A heat pump makes its working fluid colder than the outdoor air so it can absorb heat. The machine then uses electricity to compress the fluid, making it hot enough to release heat indoors.

### Why can it deliver more heat than the electricity it uses?

Use the same unit for all energy quantities. Suppose the machine uses one unit of electrical energy and takes two more units of energy from the outdoor air.

![One unit of electricity and two units of energy from outdoors provide three units of heat indoors.](../assets/visuals/example-heat-pump-en.svg)

In this example, the house receives three units of heat: two taken from outdoors and one supplied as electricity.

**The machine does not turn one into three. It uses electricity to move additional energy that already exists elsewhere.**

Three is an illustrative heating coefficient of performance (COP): heat delivered divided by electrical energy used. This is a simplified model; actual efficiency depends on temperatures and equipment.

**Try reasoning:** If a heater only turns electricity into heat without collecting additional heat from outdoors, how much heat can it deliver into the room using one unit of electricity?

---

*These are authored illustrations of the method, not recorded AI outputs or benchmark results. The definition-first passages illustrate a presentation style, not how every AI without the skill responds.*
