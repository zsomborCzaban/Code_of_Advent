import Drivers.IO;
import Usecases.Solutions;

import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> puzzle = null;

        try {
            puzzle = IO.readPuzzle("Day4/src/main/resources/input.txt");
        } catch (Exception e) {
            System.out.println("Reading the input failed: " + e);
            System.exit(1);
        }

        System.out.println(Solutions.countXmas(puzzle));
        System.out.println(puzzle.get(0).charAt(0));
        System.out.println(puzzle.toString());
    }
}