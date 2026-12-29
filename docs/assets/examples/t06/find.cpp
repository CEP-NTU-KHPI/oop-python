#include <vector>
#include <cstddef>

template <class T>
std::ptrdiff_t find(const T& required_element, const std::vector<T>& array) {
    for (std::size_t i = 0; i < array.size(); ++i)
        if (required_element == array[i])
            return static_cast<std::ptrdiff_t>(i);
    return -1;
}
