# AT_arc053_c [ARC053C] 魔法使い高橋君

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 排序
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc053_c

## 题目描述

高桥君会 $N$ 个魔法。将这些魔法分别编号为 $1$ 到 $N$ 。

开始时，气温为 $0$ 度。高桥君咏唱第 $i$ 个魔法后，气温会先上升 $a_i$ 度再下降 $b_i$ 度。

高桥君会将所有魔法都咏唱一遍。这期间气温的最大值为 $X$ 度。高桥君可以自己决定咏唱魔法的顺序，来使 $X$ 的值尽量小。

求最小的 $X$ 值。

## 输入格式

输入按以下形式：
$$ N $$
$$ a_1 \space b_1 $$
$$ : $$
$$ a_N \space b_N $$

## 输出格式

输出 $X$ 的最小值。

## 输入输出样例
### 输入样例1
```
1
10 20
```
### 输出样例1
```
10
```
### 样例解释1
咏唱唯一一个魔法。气温的变化如下：$0 → 10 → -10$ 。
### 输入样例2
```
2
30 20
10 20
```
### 输出样例2
```
20
```
### 样例解释2
先咏唱第 $2$ 个魔法，再咏唱第 $1$ 个魔法，气温变化如下： $0 →10 → -10 → 20 → 0$ 。
### 输入样例3
```
5
5 10
10 5
10 15
15 10
20 20
```
### 输出样例3
```
10
```
### 样例解释3
举例来说，可以按 $1,3,5,2,4$ 的顺序咏唱魔法。

## 提示

- $1 \le N \le 10^5$
- $a_i,b_i$ 都是整数。
- $1 \le a_i,b_i \le 10^9$

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_arc053_c [ARC053C] 魔法使い高橋君

- 作者：wja_OwO（UID 1629860）
- 发布时间：2026-09-07 22:35
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/efi0aa7j

# 题解 AT_arc053_c [ARC053C] 魔法使い高橋君
### 闲话：
~~这道题真的有青吗，我咋感觉就是黄到绿吧~~
## 题目描述

高桥君会 $N$ 个魔法。将这些魔法分别编号为 $1$ 到 $N$ 。
开始时，气温为 $0$ 度。高桥君咏唱第 $i$ 个魔法后，气温会先上升 $a_i$ 度再下降 $b_i$ 度。
高桥君会将所有魔法都咏唱一遍。这期间气温的最大值为 $X$ 度。高桥君可以自己决定咏唱魔法的顺序，来使 $X$ 的值尽量小。求最小的 $X$ 值。

## 思路
观察发现，魔法可以分两类：降温组是咏唱后温度最终会下降或者不变，降温组是温度最终上升，想让最大值最小，肯定是先用降温组，直接模拟整个过程，不断更新最大值即可。
然后用升温组，因为 $x$ 不断变大，所以就模拟当前最大值。

为什么这样可以？大家可以这么理解，在模拟一组魔法时，降温组不断降低，升温时就只是一个由低谷返回原来的过程，就像是在给升温组一个容错，前面降得越低，容错越大，越不容易返回原来

## 证明
#### (~~写的太难看了，觉得晕就跳过吧QwQ~~)

设当前温度为 $T$，考虑相邻的两个魔法 $i,j$。

先 $i$ 后 $j$ 的局部最大温度为：
$$M_{ij}=T+\max(a_i,\ a_i-b_i+a_j)$$

先 $j$ 后 $i$ 的局部最大温度为：
$$M_{ji}=T+\max(a_j,\ a_j-b_j+a_i)$$

执行完这两个魔法后的总变化均为 $(a_i-b_i)+(a_j-b_j)$，与顺序无关，所以只需比较 $M_{ij}$ 和 $M_{ji}$。

---

#### 两个都满足 $a\le b$

如果 $a_i\le a_j$：

$\because a_i\le b_i$，所以 $a_i-b_i+a_j\le a_j$。

$\therefore M_{ij}\le T+a_j$

$\because M_{ji}\ge T+a_j$

$\therefore M_{ij}\le M_{ji}$。因此 $a\le b$ 的魔法按 $a$ 升序。

---

#### 两个都满足 $a>b$

若 $b_i\ge b_j$：

$\because b_i\ge b_j$

$\therefore a_i-b_i+a_j\le a_i-b_j+a_j$。

又 $\because a_j>b_j$

$\therefore a_i<a_i+a_j-b_j$。

$\therefore M_{ij}\le T+a_i+a_j-b_j$

$\because M_{ji}\ge T+a_i+a_j-b_j$

$\therefore M_{ij}\le M_{ji}$。因此 $a>b$ 的魔法按 $b$ 降序。

---

#### 一个 $a\le b$，一个 $a>b$

设 $a_i\le b_i$，$a_j>b_j$。

$\because a_i\le b_i$

$\therefore a_i-b_i+a_j\le a_j$。


$\therefore M_{ij}\le T+\max(a_i,a_j)$

又 $\because a_j>b_j$

$\therefore a_j-b_j+a_i>a_i$。

$\therefore M_{ji}\ge T+\max(a_i,a_j)$

所以 $M_{ij}\le M_{ji}$。因此 $a\le b$ 的魔法应排在 $a>b$ 的魔法前面。

## 大家最爱的代码部分 ^_^
```cpp
#include<iostream>
#include<algorithm>
using namespace std;
typedef long long ll;
const ll N=1e5+10;
const ll INF=1e18;
ll n,ans=-INF,cnt=0;
struct node{
    ll u,d;//u:上升的;d:下降的
    int f;//这组魔法属于哪降温组魔法
}a[N];
bool cmp(node x,node y){
    if(x.f!=y.f)return x.f<y.f;
    if(x.f==1)return x.d>y.d;
    return x.u<y.u;
}
int main(){
    cin>>n;
    for(ll i=1;i<=n;i++){
        cin>>a[i].u>>a[i].d;
        if(a[i].u-a[i].d>0)a[i].f=1;//咏唱后气温最终上升
    }
    sort(a+1,a+1+n,cmp);
    for(ll i=1;i<=n;i++){//也不用刻意区分是第几组，因为排序已经排好了
        cnt+=a[i].u;
        ans=max(ans,cnt);
        cnt-=a[i].d;
    }
    cout<<ans;
    return 0;
```

![](https://cdn.luogu.com.cn/upload/image_hosting/2x5bgzpm.png)

总的来说排序就是这道题的精华，能想到把魔法分成两类再排序，这道题就没啥问题。

#### ~~蒟蒻的第一篇题解，求通过QwQ~~
欢迎指出问题^_^

---

### 题解 2：题解：AT_arc053_c [ARC053C] 魔法使い高橋君

- 作者：cuberYida（UID 1258275）
- 发布时间：2026-09-07 21:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3vtikhlj

本题解 markdown 由 GPT 5.6 修缮，**文字均为人类所写**



结论：

先按 $a_i\le b_i$ 与 $a_i>b_i$ 分组，前组 $a_i$ 升序排序，后组 $b_i$ 降序排序。

下面给出证明：

### 零

只比较相邻两个魔法的局部峰值，就足以证明整个序列的最优性。设两个相邻魔法为 $X=(a_1,b_1), Y=(a_2,b_2)$，执行它们之前的温度为 $T$，无论执行顺序是 $XY$ 还是 $YX$，执行完两个魔法后的温度都是 $T+a_1-b_1+a_2-b_2$，所以交换 $X,Y$ 只会影响执行这两个魔法期间的最大温度，不会影响它们之前或者之后的温度。因此可以安全地进行排序。

### 一：分组

考虑 $X_1(a_1,b_1)(a_1\le b_1),Y_1(a_2,b_2)(a_2>b_2)$，设原来的温度为 $T$。

先 $X_1$ 后 $Y_1$ 时，两个可能的峰值为 $T+a_1$ 与 $T+a_1-b_1+a_2$。

因为 $a_1\le b_1$，即 $a_1-b_1\le0$，所以

$$
a_1-b_1+a_2\le 0+a_2\le a_2
$$

因此

$$
ans_1\le\max(T+a_1,T+a_2)
$$

先 $Y_1$ 后 $X_1$ 时，两个可能的峰值为 $T+a_2$ 与 $T+a_2-b_2+a_1$。

因为 $a_2>b_2$，即 $a_2-b_2>0$，所以

$$
T+a_2-b_2+a_1>T+a_1
$$

因此

$$
ans_2\ge\max(T+a_1,T+a_2)
$$

综上，

$$
ans_1\le ans_2
$$

所以 $a_i\le b_i$ 在 $a_i>b_i$ 前面，一定更优。

### 二：$a_i\le b_i$ 组内

考虑 $X_2(a_1,b_1),Y_2(a_2,b_2)$。

不妨假设 $a_1\le a_2$。

先 $X_2$ 后 $Y_2$ 时，两个可能的峰值为 $T+a_1$ 与 $T+a_1-b_1+a_2$。

因为 $a_1\le b_1$，即 $a_1-b_1\le0$，所以

$$
a_1-b_1+a_2\le 0+a_2\le a_2
$$

又因为 $a_1\le a_2$，所以

$$
M_{x}\le T+a_2
$$

先 $Y_2$ 后 $X_2$ 时，第一下峰值就已经至少是 $T+a_2$。

所以

$$
M_{y}\ge T+a_2
$$

综上，

$$
M_{x}\le M_{y}
$$

所以 $a_i\le b_i$ 时，按 $a_i$ 升序排序。


### 三：$a_i>b_i$ 组内

考虑 $X_3(a_1,b_1),Y_3(a_2,b_2)$，

不妨假设 $b_1\ge b_2$

先 $X_3$ 后 $Y_3$ 时，两个可能的峰值为 $T+a_1$ 与$T+a_1-b_1+a_2$

先 $Y_3$ 后 $X_3$ 时，两个可能的峰值为 $T+a_2$ 与$T+a_2-b_2+a_1$

因为 $a_2>b_2$，即 $a_2-b_2>0$ 所以

$$
T+a_1<T+a_2-b_2+a_1
$$

又因为 $b_1\ge b_2$，所以

$$
T+a_1-b_1+a_2\le T+a_1-b_2+a_2=T+a_2-b_2+a_1
$$

所以 $X_3$ 后 $Y_3$ 时的两个峰值，都不超过 $Y_3$ 后 $X_3$ 时的第二个峰值

因此 $M_{x}\le M_{y}$

综上，$M_{x}\le M_{y}$，所以 $a_i>b_i$ 时，按 $b_i$ 降序排序。



### 四：实现

先按 $a_i\le b_i$ 与 $a_i>b_i$ 分组，前组 $a_i$ 升序排序，后组 $b_i$ 降序排序即可。

时间复杂度为 $O(n\log n)$，瓶颈在排序。

---

### 题解 3：题解：AT_arc053_c [ARC053C] 魔法使い高橋君

- 作者：Mitten（UID 1767368）
- 发布时间：2026-10-11 02:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4qe397am

## 题解：AT_arc053_c [ARC053C] 魔法使い高橋君  
---
### 题目描述
---

高桥君有 $N$ 个魔法可以改变温度，第 $i$ 个魔法使气温先上升 $a_{i}$ 度然后使气温下降 $b_{i}$ 度，每个魔法各使用一次，现在我们要安排魔法的使用顺序，最小化过程中的最高温度。

### 思路
---

我们首先可以把所有魔法分为两类，一种是 $a_{i}>b_{i}$ 的我们称为 $A$ ，一种是 $a_{i}\le b_{i}$ 的称为 $B$ ，也就是说 $A$ 魔法会使气温上升，$B$ 魔法会使气温下降，显然我们应该先使用 $B$ 魔法再使用 $A$ 魔法，因为对于一个 $A$ 魔法和一个 $B$ 魔法，先下降再上升的过程中的最大气温一定是比先上升再下降低的，于是就很容易推广到 $N$ 个魔法了。

然后我们思考如何安排每个种类里魔法的顺序

对于 $B$ 魔法，使用这种魔法的过程中最高温一定出现在某次温度上升时，又因为越后面使用的 $B$ 魔法使用时温度越低，所以我们把 $B$ 魔法按照 $a_{i}$ 从小到大排序。

对于$A$魔法，使用这种魔法的过程中最高温也一定出现在某次温度上升时，对于两个编号为 $i$ 和 $j$ 的魔法，总的温度变化量为 $a_{i}-b_{i}+a_{j}-b_{j}$ 只考虑这两个魔法，假设一开始温度为0，最高温一定为 $a_{排在前面的}-b_{排在前面的}+a_{排在后面的}$ ，由于 $a_{i}+b_{i}+a_{j}+b_{j}$ 不变，要让 $a_{排在前面的}+b_{排在前面的}+a_{排在后面的}$ 尽可能低，我们要让 $b_{排在后面的}$ 尽可能小，所以说我们把所有 $A$ 魔法按照 $b_{i}$ 从大到小排序即可。

于是我们就可以写出以下代码
```cpp
bool cmp(node x,node y){
    if(x.a-x.b<0&&y.a-y.b>=0)return 1;
    if(x.a-x.b>=0&&y.a-y.b<0)return 0;
    if(x.a-x.b<0&&y.a-y.b<0)return x.a<y.a;
    return x.b>y.b;
}
```
最后我们按照题意模拟，求出过程中的最高温度即可。


```cpp
signed main(){
    cin>>n;
    for(int i=1;i<=n;i++)cin>>p[i].a>>p[i].b;
    sort(p+1,p+n+1,cmp);
    int x=0;
    int ans=-1e9;
    for(int i=1;i<=n;i++){
        x+=p[i].a;
        ans=max(ans,x);
        x-=p[i].b;
        ans=max(ans,x);
    }
    cout<<ans<<endl;
    return 0;
}
```
~~记得开longlong~~

---

### 题解 4：题解：AT_arc053_c [ARC053C] 魔法使い高橋君

- 作者：终焉折枝（UID 837396）
- 发布时间：2026-10-10 09:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/if6kr3yn

## AT_arc053_c *1901

[C - 魔法使い高橋君](https://atcoder.jp/contests/arc053/tasks/arc053_c)

给出 $n$ 次操作，每次操作都让温度先上升 $a_i$ 再让温度下降 $b_i$。操作顺序不定，问最大温度的最小值。

$1 \le n \le 10 ^ 5, 1 \le a_i \le b_i$。

---

这么简单的题做了 1h 还有救吗，我貌似刚开始给邻项交换忘了。

首先我们先考虑温度对答案造成的贡献，不难发现贡献大致分为两类，一类是 $a_i \le b_i$ 的，可以使得操作后的温度向下降低或不变，另一类是 $a_i > b_i$ 的，这部分操作之后会使温度上升。首先第一类一定先操作，这是显然的，不然你温度降低就没有用了。

接下来我们分类之后考虑每一类内的使用顺序，首先第一类，我们可以考虑按照 $a_i$ 从小大大排序，原因是这样的，我们发现如果使用了第一类操作，设使用某次操作前的温度为 $t$，那么使用后的温度为 $t + a_i - b_i \le t$，那么我们在过程中能记录 $\max$ 的位置只有 $t + a_i$，而操作后后面的也变小，为了 $\min (t + a_i)$，我们直接按 $a_i$ 从小到大排序去做是很有道理的。

其次是第二类，也是最难的一部分。我们考虑第一类操作完之后的状态，一定是 $t \le 0$，那么对于现在的每一次操作难以判断到底先操作哪一个，我们考虑邻项交换，我们假设对于 $a_1, b_1$ 和 $a_2, b_2$ 的顺序和反着各来一次。记录贡献的地方显然是第二次操作刚加上第二个 $a$ 的时候，因为此时必然大于第一次只加一个 $a$ 的时候，所以我们如果第一种方案的答案小于第二种方案，则有 $a_1 - b_1 +a_2 < a_2 - b_2 + a_1$，化简得 $b_1 > b_2$，所以我们直接对于第二类按照 $b$ 降序排序。

时间复杂度 $\mathcal{O}(n \log n)$。

---

### 题解 5：题解：AT_arc053_c [ARC053C] 魔法使い高橋君

- 作者：Wyh_dailyAC（UID 1666970）
- 发布时间：2026-09-14 21:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kyaeampf

## Sol

交换论证 NB。

我交换论证的练习题。以下为心路历程。

---

首先，考虑两个相邻的魔法 $i,j$。

如果 $i$ 在前，$j$ 在后，则局部的 $\max$ 就是 $\max(a_i,a_i-b_i+a_j)$；否则，则局部的 $\max$ 就是 $\max(a_j,a_j-b_j+a_i)$。

可惜这个偏序不满足传递性，反例很好找，所以不能直接把这个关系放过去 comp。

不妨从之前的式子找找灵感。

经历瞪眼的煎熬后，可以想到，从 $a_i$ 和 $b_i$ 的大小角度考虑。毕竟，有个容易的贪心，就是 $a_i<b_i$ 的放前面，其他的放后面，只不过具体证明不大会。由上面的直觉还可以想到，要先研究各组别内的顺序，再考虑整体顺序。

分类讨论：

- 第一类 $a_i<b_i$ 一类里，钦定两个相邻的 $i,j$ 有 $a_i\le a_j$，则对于 $\max(a_i,a_i-b_i+a_j)$，不难发现后者 $a_i-b_i+a_j\le a_j$，所以 $\max(a_i,a_i-b_i+a_j)\le a_j$，而 $\max(a_j,a_j-b_j+a_i)$ 也有 $a_j-b_j+a_i\le a_i\le a_j$ 且其第一项为 $a_j$，所以 $\max(a_j,a_j-b_j+a_i)=a_j$，综上 $\max(a_i,a_i-b_i+a_j)\le\max(a_j,a_j-b_j+a_i)$，即 $i$ 放在 $j$ 前面的情况不劣。

  于是，对于 $a_i<b_i$ 这一大类中，应该按照 $a_i$ 升序排序。

- 第二类 $a_i\ge b_i$ 一类，其实同上理，钦定 $a_i\le a_j$，对于 $\max(a_i,a_i-b_i+a_j)$ 有 $a_i-b_i+a_j\ge a_j\ge a_i$ 即 $\max(a_i,a_i-b_i+a_j)\ge a_j$，对于 $\max(a_j,a_j-b_j+a_i)$ 有 $a_j-b_j+a_i\ge a_i$ 可是推不出来东西。

  尴尬了，目前的钦定推不出任何东西，换一种。

  钦定 $b_i\le b_j$，对于 $\max(a_i,a_i-b_i+a_j)$ 有 $a_i-b_i+a_j\ge a_i-a_j+a_j=a_i$ 即 $\max(a_i,a_i-b_i+a_j)=a_i-b_i+a_j$，对于 $\max(a_j,a_j-b_j+a_i)$ 有 $a_j-b_j+a_i\le a_j-b_i+a_i=\max(a_i,a_i-b_i+a_j)$ 且 $a_j\le a_j-b_i+a_i=\max(a_i,a_i-b_i+a_j)$ 所以 $\max(a_j,a_j-b_j+a_i)\le\max(a_i,a_i-b_i+a_j)$。

  因此 $a_i\ge b_i$ 这一类应该按照 $b_i$ 降序排序。

至于两类谁在前呢？直觉上是第一类在前，实际上是仿照上理易证的，留给读者作为思考题。

---

:::success[Code]{open}

```cpp line-numbers
#include <bits/stdc++.h>
#define sfr return cerr << "safe\n", 0;
#define sf_void return cerr << "safe\n", void();
using namespace std;
using ll = long long;
using i128 = __int128;
using pr = pair<int, int>;
using prt = tuple<int, int>;
using tpt = tuple<int, int, int>;

int n; vector<pr> shang, xia, zhong, vec;
ll ans = -1e18, cur;

auto main() -> signed {
    ios::sync_with_stdio(false);
    cin.tie(nullptr), cout.tie(nullptr);
    cin >> n;
    for (int i = 1, u, v; i <= n; ++i) {
        cin >> u >> v;
        vec.emplace_back(u, v);
        // if (u < v) xia.emplace_back(u, -v);
        // if (u == v) zhong.emplace_back(u, v);
        // if (u >= v) shang.emplace_back(-u, v);
    }
    sort(vec.begin(), vec.end(), [&](const pr &a, const pr &b) {
        if (a.first >= a.second && b.first < b.second || a.first < a.second && b.first >= b.second) return (a.first < a.second && b.first >= b.second);
        if (a.first < a.second) return a.first < b.first;
        return a.second > b.second;
        // return max(a.first, a.first - a.second + b.first) < max(b.first, b.first - b.second + a.first);
    });
    for (auto &[u, v] : vec) {
        cur += u, ans = max(ans, cur);
        cur -= v;
    }
    cout << ans << "\n";
    // sort(shang.begin(), shang.end()), sort(xia.begin(), xia.end());
    // ll sum = 0, maxn = 0;
    // for (auto &[u, v] : xia) {
    //     // v = -v;
    //     sum += u, maxn = max(maxn, sum);
    //     sum += v;
    // }
    // for (auto &[u, v] : zhong) {
    //     sum += u, maxn = max(maxn, sum);
    //     sum -= v;
    // }
    // for (auto &[u, v] : shang) {
    //     sum -= u, maxn = max(maxn, sum);
    //     sum -= v;
    // }
    // cout << maxn << "\n";
}
```

:::

---

### 题解 6：【贪心、交换论证】ARC053C

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-09-22 12:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dcaarhvj

# 【贪心、交换论证】ARC053C

排序贪心好题！

## 题意

有 $N$ 个魔法。施放第 $i$ 个魔法时，当前温度会先上升 $a_i$，再下降 $b_i$。

初始温度为 $0$，每个魔法都要恰好施放一次，可以自由决定施放顺序。求整个过程中可能达到的最高温度的最小值。

## 思路

考虑第 $i$ 个魔法和第 $j$ 个魔法哪个应该先使用。

假设施放这两个魔法之前的温度为 $cur$。

如果先施放 $i$，再施放 $j$，温度依次变为

$$
cur\to cur+a_i\to cur+a_i-b_i\to cur+a_i-b_i+a_j
$$

这两个魔法施放过程中，相对于 $cur$ 的最高温度为

$$
P_{ij}=\max(a_i,a_i-b_i+a_j)
$$

如果先施放 $j$，再施放 $i$，相对于 $cur$ 的最高温度为

$$
P_{ji}=\max(a_j,a_j-b_j+a_i)
$$

无论采用哪一种顺序，施放完两个魔法之后，温度都变化了

$$
(a_i-b_i)+(a_j-b_j)
$$

因此，交换这两个相邻魔法不会影响后面的过程。若要让 $i$ 排在 $j$ 前面不劣，需要满足

$$
\max(a_i,a_i-b_i+a_j)
\le
\max(a_j,a_j-b_j+a_i)
$$

左边的两个式子都不能超过右边的最大值，所以分别考虑。

首先需要

$$
a_i\le\max(a_j,a_j-b_j+a_i)
$$

它成立，当且仅当下面两个条件至少满足一个：

$$
a_i\le a_j
$$

或

$$
a_j\ge b_j
$$

其次需要

$$
a_i-b_i+a_j\le\max(a_j,a_j-b_j+a_i)
$$

它成立，当且仅当下面两个条件至少满足一个：

$$
a_i\le b_i
$$

或

$$
b_i\ge b_j
$$

所以，$i$ 排在 $j$ 前面不劣的条件可以写成

$$
(a_i\le a_j\ \text{或}\ a_j\ge b_j)
\quad\text{且}\quad
(a_i\le b_i\ \text{或}\ b_i\ge b_j)
$$

将两组“或”组合起来，一共有下面四种情况，并且**每种情况都有明确的现实含义**：

- $a_i\le a_j$ 且 $a_i\le b_i$：提示在施放后能够降温的一组中，可以优先考虑上升量较小的魔法；
- $a_i\le a_j$ 且 $b_i\ge b_j$：上升得更少、下降得更多的魔法放在前面；
- $a_j\ge b_j$ 且 $a_i\le b_i$：施放后能够降温的魔法放在施放后会升温的魔法前面；
- $a_j\ge b_j$ 且 $b_i\ge b_j$：提示在施放后会升温的一组中，可以优先考虑下降量较大的魔法。

直接把这四种情况揉成一个排序规则并不直观，因此**先按照一个魔法施放后的净效果分组**。

### 先放 $a_i\le b_i$ 的魔法

假设魔法 $i$ 满足 $a_i\le b_i$，魔法 $j$ 满足 $a_j>b_j$。

此时，第一个条件中的 $a_j\ge b_j$ 成立，第二个条件中的 $a_i\le b_i$ 也成立，所以一定有

$$
P_{ij}\le P_{ji}
$$

因此，所有满足 $a_i\le b_i$ 的魔法都可以放在前面，所有满足 $a_i>b_i$ 的魔法都放在后面。

### 前半部分按照 $a_i$ 从小到大排序

对于两个都满足 $a\le b$ 的魔法 $i,j$，第二组条件中的 $a_i\le b_i$ 已经成立。

因此，只要令

$$
a_i\le a_j
$$

第一组条件也一定成立，$i$ 放在 $j$ 前面就不会更劣。

所以，前半部分按照 $a_i$ 从小到大排序。

### 后半部分按照 $b_i$ 从大到小排序

对于两个都满足 $a>b$ 的魔法 $i,j$，第一组条件中的 $a_j\ge b_j$ 已经成立。

而 $a_i\le b_i$ 不成立，所以第二组条件只能依靠

$$
b_i\ge b_j
$$

来满足。

所以，后半部分按照 $b_i$ 从大到小排序。

最终的排序规则为：

1. 将所有满足 $a_i\le b_i$ 的魔法放在前面，并按照 $a_i$ 从小到大排序；
2. 将所有满足 $a_i>b_i$ 的魔法放在后面，并按照 $b_i$ 从大到小排序。

按照这个顺序模拟温度变化，记录每次温度上升后的最大值即可。

总时间复杂度为 $O(N\log N)$。

## 代码

[提交记录](https://atcoder.jp/contests/arc053/submissions/79430456)

:::info[代码]
```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long LL;
typedef pair<LL, LL> PLL;

bool cmp1(const PLL &o1, const PLL &o2) {
    return o1.first < o2.first;
}

bool cmp2(const PLL &o1, const PLL &o2) {
    return o1.second > o2.second;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);

    int n;
    cin >> n;

    vector<PLL> seg1, seg2;
    for (int i = 1; i <= n; i++) {
        LL a, b;
        cin >> a >> b;
        if (a <= b) {
            seg1.push_back({a, b});
        } else {
            seg2.push_back({a, b});
        }
    }

    sort(seg1.begin(), seg1.end(), cmp1);
    sort(seg2.begin(), seg2.end(), cmp2);

    LL res = 0, cur = 0;
    for (auto seg : seg1) {
        cur += seg.first;
        res = max(res, cur);
        cur -= seg.second;
    }

    for (auto seg : seg2) {
        cur += seg.first;
        res = max(res, cur);
        cur -= seg.second;
    }

    cout << res << '\n';

    return 0;
}
```

:::

---

### 题解 7：贪心贪心

- 作者：CN_how（UID 156448）
- 发布时间：2019-09-26 16:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cxmulvfa

把魔法分为三类，第一类是放完会降温的，第二类放完温度不变，第三类放完温度上升

感性理解一下，应该先放完第一类，再放第二类，再放第三类。

内部怎么排序呢，第一类按放魔法过程中的温度上升值（即ai）升序排列，第二类随意，第三类按放魔法后下降值（即bi）降序排列

（感性理解一下或者对照样例画图理解更佳）

排完序后模拟一下。。代码看看咯，cmp函数是核心。
# 注意开long long！！我就直接define了

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define maxn 100050
#define int ll
inline int read()
{
	int x = 0,f = 1;char ch = getchar();
	while(ch < '0' || ch > '9'){if(ch == '-')f = -1;ch = getchar();}
	while(ch >= '0' && ch <= '9'){x = x * 10 + ch - '0';ch = getchar();}
	return x * f;
}
struct type{
	int x,y,i;
}l[maxn];
ll maxx(ll a,ll b){return a > b ? a : b;}
bool cmp(type a,type b)
{
	if(a.i != b.i)return a.i < b.i;
	if(a.i == 1)return a.x < b.x;
	if(a.i == 3)return a.y > b.y;
	if(a.i == 2)return a.x < b.x;
}
signed main()
{
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	int n = read();
	for(int i = 1;i <= n;i++)
	{
		l[i].x = read();
		l[i].y = read();
		if(l[i].x < l[i].y)l[i].i = 1;
		else if(l[i].x > l[i].y)l[i].i = 3;
		else				l[i].i = 2;
	}
	sort(l + 1,l + n + 1,cmp);
	ll ans = -10000,t = 0;
	for(int i = 1;i <= n;++i)
	{
		t += l[i].x;
		ans = maxx(ans,t);
		t -= l[i].y;
		ans = maxx(ans,t);
	}
	cout << ans;
	return 0;
}

```

---

