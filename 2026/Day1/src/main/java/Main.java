import drivers.IO;
import usecases.Solutions;

import java.util.List;

public class Main {
    public static void main(String[] args) {
        // pass a path as the first argument to run on another file, e.g. exampleInput.txt
        String inputPath = args.length > 0 ? args[0] : "2026/Day1/src/main/resources/input.txt";

        List<Integer> ids = null;

        try {
            ids = IO.readIds(inputPath);
        } catch (Exception e) {
            System.out.println("Reading the input failed: " + e);
            System.exit(1);
        }

        long productOfMostCommonIds = Solutions.Part1(ids);
        long productOfLeastCommonIds = Solutions.Part2(ids);

        System.out.println("product of the three most common ids: " + productOfMostCommonIds);
        System.out.println("product of the three least common ids: " + productOfLeastCommonIds);
    }
}
