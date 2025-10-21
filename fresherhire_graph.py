# Base Node class
class Node:
    def run(self, data):
        raise NotImplementedError

# Graph class
class Graph:
    def __init__(self):
        self.nodes = {}
        self.edges = {}  # from_node -> list of (to_node, condition)

    def add_node(self, name, node):
        self.nodes[name] = node
        self.edges[name] = []

    def add_edge(self, from_node, to_node, condition):
        self.edges[from_node].append((to_node, condition))

    def node(self, name):
        return self.nodes[name]

    def get_edges(self, from_node):
        return self.edges[from_node]

# Sample submissions
submissions = [
    {"id": 101, "candidate": "Ram", "answer": "def calc(a,b): return a+b", "type": "coding"},
    {"id": 102, "candidate": "Sita", "answer": "", "type": "coding"},
    {"id": 103, "candidate": "Sam", "answer": "def c(a,b): return a*b", "type": "coding"},
    {"id": 104, "candidate": "Isha", "answer": "sum", "type": "coding"},
]

# Node definitions
class ReflectNode(Node):
    def run(self, submission):
        answer = submission["answer"]
        if not answer:
            submission["confidence"] = 0.2
            submission["issue"] = "Blank submission"
        elif len(answer) < 10:
            submission["confidence"] = 0.6
            submission["issue"] = "Very short answer"
        else:
            submission["confidence"] = 0.95
            submission["issue"] = ""
        return submission

class ApproveNode(Node):
    def run(self, submission):
        submission["verdict"] = "approve"
        submission["notes"] = ["Auto-approved"]
        return submission

class HumanReviewNode(Node):
    def run(self, submission):
        submission["verdict"] = "human_review"
        submission["notes"] = [submission["issue"], "Sent to human reviewer"]
        return submission

class EscalateNode(Node):
    def run(self, submission):
        submission["verdict"] = "escalate"
        submission["notes"] = ["Possible plagiarism detected", submission["issue"]]
        return submission

# Build the graph
graph = Graph()
graph.add_node("reflect", ReflectNode())
graph.add_node("approve", ApproveNode())
graph.add_node("human_review", HumanReviewNode())
graph.add_node("escalate", EscalateNode())

# Edges specify branching logic
graph.add_edge("reflect", "human_review",
               lambda sub: sub.get("confidence", 0) < 0.5)
graph.add_edge("reflect", "escalate",
               lambda sub: "return a*b" in sub.get("answer", ""))
graph.add_edge("reflect", "approve",
               lambda sub: sub.get("confidence", 0) >= 0.5 and "return a*b" not in sub.get("answer", ""))

def run_graph(submission):
    current = "reflect"
    while current is not None:
        node = graph.node(current)
        submission = node.run(submission)
        next_step = None
        for target, condition in graph.get_edges(current):
            if condition(submission):
                next_step = target
                break
        current = next_step
    return submission

if __name__ == "__main__":
    print("FresherHire Agent - LangGraph MVP\n")
    for sub in submissions:
        result = run_graph(sub)
        print(f"Candidate: {sub['candidate']}, Verdict: {result['verdict']}, Notes: {result['notes']}")
