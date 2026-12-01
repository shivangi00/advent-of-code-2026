package day_01;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.*;

public class solution {
    public static void main(String[] args) throws IOException {
        List<String> lines = Files.readAllLines(Path.of("day_01/input.txt"));

        // using a hashmap to keep track of the frequencies
        HashMap<Integer, Integer> counts = new HashMap<>();
        for (String line : lines) {
            if(line.isBlank()) continue;
            int id = Integer.parseInt(line.trim());
            counts.put(id, counts.getOrDefault(id, 0) + 1);
        }

        // put the IDs in a list and sort them from least to most common
        List<Integer> ids = new ArrayList<>(counts.keySet());
        ids.sort((a, b) -> counts.get(a) - counts.get(b));
        int n = ids.size();

        // puzzle 1: multiply the 3 most common IDs
        long puzzle1 = (long) ids.get(n - 1) * ids.get(n - 2) * ids.get(n - 3);
        System.out.println("Puzzle 1: " + puzzle1);

        // puzzle 2: multiply the 3 least common IDs
        long puzzle2 = (long) ids.get(0) * ids.get(1) * ids.get(2);
        System.out.println("Puzzle 2: " + puzzle2);
    }
}
