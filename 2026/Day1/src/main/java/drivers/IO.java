package drivers;

import java.io.BufferedReader;
import java.io.FileReader;
import java.util.ArrayList;

public class IO {

    public static ArrayList<Integer> readIds(String path) throws Exception {
        ArrayList<Integer> ids = new ArrayList<>();

        try (BufferedReader reader = new BufferedReader(new FileReader(path))) {
            String line;

            while ((line = reader.readLine()) != null) {
                line = line.trim();
                if (line.isEmpty()) {
                    continue;
                }
                ids.add(Integer.parseInt(line));
            }

        } catch (Exception exception) {
            throw new Exception("reading input file failed: " + exception);
        }

        return ids;
    }
}
