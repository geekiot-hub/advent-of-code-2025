use std::{
    collections::HashMap,
    fs::File,
    io::{BufRead, BufReader},
};

#[derive(Debug, Clone)]
struct Node {
    x: u32,
    y: u32,
    z: u32,
}

#[derive(Debug, Clone)]
struct Edge {
    node1: usize,
    node2: usize,
    distance: f64,
}

struct UnionFind {
    parent: Vec<usize>,
    rank: Vec<usize>,
}

impl UnionFind {
    fn new(size: usize) -> Self {
        UnionFind {
            parent: (0..size).collect(),
            rank: vec![0; size],
        }
    }

    fn find(&mut self, x: usize) -> usize {
        if self.parent[x] != x {
            self.parent[x] = self.find(self.parent[x]);
        }
        self.parent[x]
    }

    fn union(&mut self, x: usize, y: usize) -> bool {
        let root_x = self.find(x);
        let root_y = self.find(y);

        if root_x == root_y {
            return false;
        }

        if self.rank[root_x] < self.rank[root_y] {
            self.parent[root_x] = root_y;
        } else if self.rank[root_x] > self.rank[root_y] {
            self.parent[root_y] = root_x;
        } else {
            self.parent[root_y] = root_x;
            self.rank[root_x] += 1;
        }
        true
    }
}

impl Node {
    fn new(x: u32, y: u32, z: u32) -> Node {
        Node { x, y, z }
    }

    fn dist(&self, other: &Node) -> f64 {
        let (x1, y1, z1) = (self.x as f64, self.y as f64, self.z as f64);
        let (x2, y2, z2) = (other.x as f64, other.y as f64, other.z as f64);

        ((x1 - x2).powi(2) + (y1 - y2).powi(2) + (z1 - z2).powi(2)).sqrt()
    }
}

pub fn main() {
    let file = File::open("./src/day_8/input.txt").unwrap();
    let reader = BufReader::new(file);

    let data: Vec<Vec<u32>> = reader
        .lines()
        .map(|f| f.unwrap().split(',').map(|n| n.parse().unwrap()).collect())
        .collect();
    let nodes: Vec<Node> = data
        .into_iter()
        .map(|d| Node::new(d[0], d[1], d[2]))
        .collect();

    let n = nodes.len();

    // Generate all pairs of nodes with their distances
    let mut all_pairs: Vec<(usize, usize, f64)> = Vec::new();
    for i in 0..n {
        for j in (i + 1)..n {
            let dist = nodes[i].dist(&nodes[j]);
            all_pairs.push((i, j, dist));
        }
    }

    // Sort pairs by distance (shortest first)
    all_pairs.sort_by(|a, b| a.2.partial_cmp(&b.2).unwrap());

    // Use Union-Find to manage circuits
    let mut uf = UnionFind::new(n);
    let mut last_connected_pair: Option<(usize, usize)> = None;

    // Process pairs until all nodes are in one circuit
    for (i, j, _) in all_pairs {
        // Check if all nodes are already in one circuit
        let first_root = uf.find(0);
        let all_in_one = (1..n).all(|k| uf.find(k) == first_root);

        if all_in_one {
            break;
        }

        // If nodes are in different circuits, connect them
        if uf.union(i, j) {
            last_connected_pair = Some((i, j));
        }
    }

    // Calculate the result for Part Two
    if let Some((i, j)) = last_connected_pair {
        let result = nodes[i].x * nodes[j].x;
        println!("Part Two Result: {}", result);
        println!("Last connected nodes: {} and {}", i, j);
        println!("X coordinates: {} and {}", nodes[i].x, nodes[j].x);
    } else {
        println!("No connections were made");
    }

    // Debug info: check final circuit count
    let mut circuit_roots: HashMap<usize, usize> = HashMap::new();
    for i in 0..n {
        let root = uf.find(i);
        *circuit_roots.entry(root).or_insert(0) += 1;
    }
    println!("Final number of circuits: {}", circuit_roots.len());
}
