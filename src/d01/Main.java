/*!
* This file is part of advent-of-code-2025. It contains solutions
* to adventofcode.com's 2025 problems.
* Copyright (C) 2026, Luca Schnellmann <oss@lusc.ch>
*
* This program is free software: you can redistribute it and/or modify
* it under the terms of the GNU General Public License as published by
* the Free Software Foundation, either version 3 of the License, or
* (at your option) any later version.
*
* This program is distributed in the hope that it will be useful,
* but WITHOUT ANY WARRANTY; without even the implied warranty of
* MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
* GNU General Public License for more details.
*
* You should have received a copy of the GNU General Public License
* along with this program.  If not, see <https://www.gnu.org/licenses/>.
*/


package d01;

import java.io.IOException;
import java.nio.file.Path;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        System.out.printf("Subtask 1: %s%n", s1());
        System.out.printf("Subtask 2: %s%n", s2());
    }
    public static int s1() {
        int r = 50;
        int c = 0;
        try (var file = new Scanner(Path.of("src/d01/input"))) {
            while (file.hasNextLine()) {
                var line = file.nextLine();
                if (line.isBlank()) {
                    continue;
                }

                var dir = line.charAt(0);
                var amount = Integer.parseInt(line.substring(1), 10);
                r += switch(dir) {
                    case 'L' -> -amount;
                    case 'R' -> amount;
                    default -> throw new IllegalArgumentException("Unknown direction " + dir);
                };
                r += 100;
                r %= 100;

                if (r == 0) {
                    ++c;
                }
            }
        } catch (IOException e) {
            System.err.println("Could not open input.");
        }

        return c;
    }
    public static int s2() {
        int r = 50;
        int c = 0;
        try (var file = new Scanner(Path.of("src/d01/input"))) {
            while (file.hasNextLine()) {
                var line = file.nextLine();
                if (line.isBlank()) {
                    continue;
                }

                var dir = line.charAt(0);
                var amount = Integer.parseInt(line.substring(1), 10);
                int before = r;

                r += switch(dir) {
                    case 'L' -> -(amount % 100);
                    case 'R' -> amount % 100;
                    default -> throw new IllegalArgumentException("Unknown direction " + dir);
                };

                c += amount / 100;

                if ((before != 0 && r <= 0) || r >= 100) {
                    ++c;
                }

                r += 100;
                r %= 100;
            }
        } catch (IOException e) {
            System.err.println("Could not open input.");
        }

        return c;
    }
}
