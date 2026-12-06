
import asyncio

from mistralai import agents

from reviewer import payment_reviewer

async def on_alert(alert_id: str) -> agents.TurnState:
    session = await payment_reviewer.start_session(idempotency_key=f"alert:{alert_id}")
    state = await session.run(
        f"Review transaction monitoring alert {alert_id}.",
        idempotency_key=f"alert:{alert_id}:review",
    )
    if isinstance(state, agents.Busy):  # another turn runs in this session: wait for it
        state = await state.turn.result()
    return state

async def main() -> None:
    first = await on_alert("4711")
    again = await on_alert("4711")  # the monitoring system sent the alert twice
    print(again.session_id == first.session_id, again.turn_id == first.turn_id)

asyncio.run(main())
