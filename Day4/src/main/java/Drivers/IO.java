package Drivers;

import java.io.BufferedReader;
import java.io.FileReader;
import java.util.ArrayList;
import java.util.List;

public class IO {

    public static List<String> readPuzzle(String path) throws Exception{
        List<String> puzzle = new ArrayList<>();

        try (BufferedReader reader = new BufferedReader(new FileReader(path))) {
            String line;

            while ((line = reader.readLine()) != null) {
                puzzle.add(line);
            }

        } catch (Exception exception){
            throw new Exception("reading input file failed: " + exception);
        }

        return puzzle;

    }

}
