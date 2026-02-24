from typing import Annotated, TypedDict, Literal
import operator
from langgraph.graph import StateGraph, add_messages, START, END
from rich import print
from dataclasses import dataclass

# def reducer(a: list[str], b: list[str]) -> list[str]:
#     return a + b


@dataclass
class State:
    nodes_path: Annotated[list[str], operator.add]
    current_number: int = 0
    # nodes_path: Annotated[
    #     list[str], add_messages
    # ]  # repare que a saida dos nodes agora é uma humanMessage


def node_a(state: State) -> State:
    output_state: State = State(nodes_path=["A"], current_number=state.current_number)
    print("> node_a", f"{state=}", f"{output_state=}")
    return output_state


def node_b(state: State) -> None:
    output_state: State = State(nodes_path=["B"], current_number=state.current_number)
    print("> node_b", f"{state=}", f"{output_state=}")
    return output_state


def node_c(state: State) -> None:
    output_state: State = State(nodes_path=["C"], current_number=state.current_number)
    print("> node_c", f"{state=}", f"{output_state=}")
    return output_state


def conditional(state: State) -> Literal["goes_to_b", "goes_to_c"]:
    if state.current_number >= 50:  # noqa: PLR2004
        return "goes_to_c"
    return "goes_to_b"


# builder do grafo
builder = StateGraph(State)

builder.add_node("A", node_a)
builder.add_node("B", node_b)
builder.add_node("C", node_c)

# conectando as arestas
builder.add_edge(START, "A")
builder.add_conditional_edges("A", conditional, {"goes_to_b": "B", "goes_to_c": "C"})
builder.add_edge("B", END)
builder.add_edge("C", END)


# Compilar o grafo
graph = builder.compile()

# criar gráfico do grafo completo
graph.get_graph().draw_mermaid_png(output_file_path="graph.png")

response = graph.invoke(State(nodes_path=[]))
print(f"{response=}")

response = graph.invoke(State(nodes_path=[], current_number=51))
print(f"{response=}")
