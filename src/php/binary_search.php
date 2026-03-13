<?php
// Iterative binary search
/**
    * @param Integer[] $arr
    * @param Integer $target
    * @return Integer
    */
function binary_search($arr, $target){
    $left = 0;
    $right = count($arr) - 1;

    while ($left <= $right) {
        $mid = intdiv($left + $right, 2);
        $guess = $arr[$mid];

        if ($guess == $target) {
            return $mid;
        }

        if ($guess > $target){
            $right = $mid - 1;
        } else {
            $left = $mid + 1;
        }
    }
    return -1;
}

$nums = array(1, 2, 3, 4, 5);
$value = 4;
# Expected result: 3
echo  binary_search($nums, $value);

?>