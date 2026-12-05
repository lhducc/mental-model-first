# Beyond the definition

Two authored examples of the Mental Model First approach. These are illustrative explanations, not recorded model outputs, benchmark results or evidence of learning gains. The short definition-first passages are illustrative summaries, not claims about how an unmodified AI necessarily responds.

[Tiếng Việt](README.vi.md) · [Back to project](../README.md)

## 1. Why do message queues help a busy service?

**Definition-first:** A message queue buffers asynchronous work and decouples producers from consumers.

**Mental-model-first:** Imagine an online shop receives 120 orders at once, but its order-processing service can handle only 40 orders per minute. If every customer must wait for processing to finish, a sudden rush can make the shop feel unresponsive.

Instead, the shop can accept an order, put a task in a waiting line and let a worker process that line at its own pace. Once the task has been accepted reliably, the shop can acknowledge receipt without pretending the order has already been fulfilled.

![An initial burst of 120 tasks is drained by a worker processing 40 tasks per minute, with no new arrivals.](../assets/visuals/example-queue-en.svg)

After one minute, 80 tasks remain; after two, 40 remain; after three, none remain (assuming no new arrivals and a steady processing rate).

**The queue changes when work is processed, not how much work the worker can do.** This is the idea behind buffering and asynchronous processing. Producers submit tasks; consumers process them independently.

The model is simplified: real queues have capacity limits, retries and delivery guarantees. Accepting a task is not the same as successfully finishing it.

**Try reasoning:** If 60 tasks arrive every minute and the worker can handle only 40 per minute, will the waiting line eventually disappear? What would need to change?

## 2. How can a heat pump deliver more heat than the electrical energy it uses?

**Definition-first:** A heat pump transfers thermal energy from a colder region to a warmer region using external work.

**Mental-model-first:** Imagine a house that needs warming in winter. An electric resistance heater turns electrical energy into heat. A heat pump takes a different route: it uses electrical energy to move heat that already exists outside into the house.

Even cold outdoor air contains thermal energy. A refrigerant absorbs heat outdoors at a lower temperature, a compressor uses work to raise its pressure and temperature, and the refrigerant releases heat indoors. An expansion device then reduces its pressure so the cycle can repeat.

![Illustrative energy balance: 2 units of outdoor heat and 1 unit of electrical work yield 3 units of indoor heat.](../assets/visuals/example-heat-pump-en.svg)

In this illustrative steady-state example, 2 units of heat taken from outdoors plus 1 unit of electrical work deliver 3 units of heat indoors.

**The heat pump does not create extra energy; it moves existing heat using work.** The heating coefficient of performance (COP) is the heat delivered divided by the electrical energy supplied: 3 in this example.

This is an idealized energy balance, not a product performance claim. Actual performance depends on outdoor and indoor temperatures, equipment and operating conditions. The refrigeration cycle requires work; heat does not spontaneously flow from colder to warmer surroundings.

**Try reasoning:** If outdoor temperatures fall and the indoor temperature stays the same, why might the heat pump need more electrical work to deliver the same amount of heat?

---

These examples illustrate a method. They are not a fixed response template; depth and visuals should fit the learner's question.
