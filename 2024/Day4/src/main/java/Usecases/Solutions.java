package Usecases;

import java.util.*;

public class Solutions {

    public static int countXmas(List<String> puzzle) {
        int xmasCount = 0;
        String XMAS_STRING = "XMAS";

        for (int i = 0; i < puzzle.size(); i++) {
            for (int j = 0; j < puzzle.get(0).length(); j++) {
                if (puzzle.get(i).charAt(j) == 'X') {
                    //left
                    for (int k = 1; k <= 3; k++) {
                        try {
                            if (puzzle.get(i).charAt(j-k) != XMAS_STRING.charAt(k)) {
                               break;
                            }
                            if (k == 3) {
                                xmasCount++;
                            }
                        } catch (IndexOutOfBoundsException ignored) {

                        } catch (Exception e){
                            throw new Error(e);
                        }
                    }

                    //right
                    for (int k = 1; k <= 3; k++) {
                        try {
                            if (puzzle.get(i).charAt(j+k) != XMAS_STRING.charAt(k)) {
                                break;
                            }
                            if (k == 3) {
                                xmasCount++;
                            }
                        } catch (IndexOutOfBoundsException ignored) {

                        } catch (Exception e){
                            throw new Error(e);
                        }
                    }

                    //up
                    for (int k = 1; k <= 3; k++) {
                        try {
                            if (puzzle.get(i-k).charAt(j) != XMAS_STRING.charAt(k)) {
                                break;
                            }
                            if (k == 3) {
                                xmasCount++;
                            }
                        } catch (IndexOutOfBoundsException ignored) {

                        } catch (Exception e){
                            throw new Error(e);
                        }
                    }

                    //down
                    for (int k = 1; k <= 3; k++) {
                        try {
                            if (puzzle.get(i+k).charAt(j) != XMAS_STRING.charAt(k)) {
                                break;
                            }
                            if (k == 3) {
                                xmasCount++;
                            }
                        } catch (IndexOutOfBoundsException ignored) {

                        } catch (Exception e){
                            throw new Error(e);
                        }
                    }

                    //left-up
                    for (int k = 1; k <= 3; k++) {
                        try {
                            if (puzzle.get(i-k).charAt(j-k) != XMAS_STRING.charAt(k)) {
                                break;
                            }
                            if (k == 3) {
                                xmasCount++;
                            }
                        } catch (IndexOutOfBoundsException ignored) {

                        } catch (Exception e){
                            throw new Error(e);
                        }
                    }

                    //left-down
                    for (int k = 1; k <= 3; k++) {
                        try {
                            if (puzzle.get(i-k).charAt(j+k) != XMAS_STRING.charAt(k)) {
                                break;
                            }
                            if (k == 3) {
                                xmasCount++;
                            }
                        } catch (IndexOutOfBoundsException ignored) {

                        } catch (Exception e){
                            throw new Error(e);
                        }
                    }

                    //right down
                    for (int k = 1; k <= 3; k++) {
                        try {
                            if (puzzle.get(i+k).charAt(j+k) != XMAS_STRING.charAt(k)) {
                                break;
                            }
                            if (k == 3) {
                                xmasCount++;
                            }
                        } catch (IndexOutOfBoundsException ignored) {

                        } catch (Exception e){
                            throw new Error(e);
                        }
                    }

                    //right-up
                    for (int k = 1; k <= 3; k++) {
                        try {
                            if (puzzle.get(i+k).charAt(j-k) != XMAS_STRING.charAt(k)) {
                                break;
                            }
                            if (k == 3) {
                                xmasCount++;
                            }
                        } catch (IndexOutOfBoundsException ignored) {

                        } catch (Exception e){
                            throw new Error(e);
                        }
                    }
                }


            }
        }
        return xmasCount;
    }




    public static int countXmasDifferentSolution(List<String> puzzle) {
        int xmasCount = 0;
        for (int i = 0; i < puzzle.size(); i++) {
//            System.out.println("i: " + i);
            for (int j = 0; j < puzzle.get(0).length(); j++) {
                Queue<List<Integer>> letterQueue = new LinkedList<>();

//                System.out.println("j: " + j);
                if (puzzle.get(i).charAt(j) == 'X') {
                    for (int k = -1; k <= 1; k++) {
                        for (int l = -1; l <= 1; l++) {
                                letterQueue.add(Arrays.asList(i + k, j + l));

                        }
                    }
                }

                int queueSize = letterQueue.size();
                for(int n = 0; n < queueSize; n++) {
                    List<Integer> coords = letterQueue.remove();

                    try {
                        if (puzzle.get(coords.get(0)).charAt(coords.get(1)) == 'M') {
                            for (int k = -1; k <= 1; k++) {
                                for (int l = -1; l <= 1; l++) {
                                        letterQueue.add(Arrays.asList(coords.get(0) + k, coords.get(1) + l));

                                }
                            }
                        }
                    } catch (IndexOutOfBoundsException ignored) {

                    } catch (Exception e){
                        throw new Error(e);
                    }
                }

                queueSize = letterQueue.size();
                for(int n = 0; n < queueSize; n++) {
                    List<Integer> coords = letterQueue.remove();

                    try {
                        if (puzzle.get(coords.get(0)).charAt(coords.get(1)) == 'A') {
                            for (int k = -1; k <= 1; k++) {
                                for (int l = -1; l <= 1; l++) {
                                        letterQueue.add(Arrays.asList(coords.get(0) + k, coords.get(1) + l));
                                }
                            }
                        }
                    } catch (IndexOutOfBoundsException ignored) {

                    } catch (Exception e){
                        throw new Error(e);
                    }
                }

                queueSize = letterQueue.size();
                for(int n = 0; n < queueSize; n++) {
                    List<Integer> coords = letterQueue.remove();

                    try {
                        if (puzzle.get(coords.get(0)).charAt(coords.get(1)) == 'S') {
                            System.out.println(coords.toString());
                           xmasCount++;
                        }
                    } catch (IndexOutOfBoundsException ignored) {

                    } catch (Exception e){
                        throw new Error(e);
                    }
                }
            }
        }

        return xmasCount;
    }
}
