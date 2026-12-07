package usecases;

import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.PriorityQueue;

public class Solutions {
    public static long Part1(List<Integer> ids){
        HashMap<Integer, Integer> idCounts = new HashMap<>();
        PriorityQueue<Integer> idQueue = new PriorityQueue<>(Comparator.comparingInt(idCounts::get));

        for(Integer id : ids) {
            idQueue.remove(id);
            idCounts.put(id, idCounts.getOrDefault(id, 0) + 1);

            idQueue.offer(id);
            if(idQueue.size() > 3) {
                idQueue.poll();
            }
        }

        long product = 1;
        for(Integer idRes : idQueue) {
            product *= idRes;
        }

        return product;
    }

    public static long Part2(List<Integer> ids){
        HashMap<Integer, Integer> idCounts = new HashMap<>();
        PriorityQueue<Integer> idQueue = new PriorityQueue<>(Comparator.comparingInt(idCounts::get).reversed());

        // count every id first, only then pick the least common ones,
        // otherwise an evicted id can never come back once the others overtake it
        for(Integer id : ids) {
            idCounts.put(id, idCounts.getOrDefault(id, 0) + 1);
        }

        for(Integer id : idCounts.keySet()) {
            idQueue.offer(id);
            if(idQueue.size() > 3) {
                idQueue.poll();
            }
        }

        long product = 1;
        for(Integer idRes : idQueue) {
            product *= idRes;
        }

        return product;
    }
}
