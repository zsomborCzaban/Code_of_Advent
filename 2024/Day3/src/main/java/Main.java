import Drivers.IO;
import Usecases.Solutions;

import java.util.List;

public class Main {
    public static void main(String[] args) {
        String corruptedMemory = "";

        try {
            corruptedMemory = IO.readCorruptedMemory("Day3/src/main/resources/input.txt");
        } catch (Exception e) {
            System.out.println("Reading the input failed: " + e);
            System.exit(1);
        }

        System.out.println("Sum of multiplications in the corrupted memory: " + Solutions.calculateUncorruptedMul(corruptedMemory));
        System.out.println("Sum of multiplications in the corrupted memory part 2: " + Solutions.part2CalculateUncorruptedMul(corruptedMemory));
    }
}