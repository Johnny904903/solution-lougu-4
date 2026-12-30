# AT_abc487_d [ABC487D] Two stamps

- 难度：提高+/省选−（difficulty=4）
- 标签：模拟, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc487_d

## 题目描述

無限に広がる二次元のマス目があり、各マスは  $ 2 $  つの整数の組  $ (r,c) $  で表されます。 具体的にはマス  $ (0,0) $  がただ  $ 1 $  つ存在し、マス  $ (0,0) $  より  $ r $  行だけ下かつ  $ c $  列だけ右にあるマスをマス  $ (r,c) $  で表します。  
ここで、 $ r,c $  は負の値をとることもあり、 $ r<0 $  のときはマス  $ (0,0) $  より  $ -r $  行だけ上、 $ c<0 $  のときは  $ -c $  列だけ左にあることを意味します。  
最初、すべてのマスは白く塗られています。

また、それぞれ  $ N,M $  個の  $ 2 $  つの整数の組からなる集合  $ S=\{(S^r_1,S^c_1), (S^r_2,S^c_2), \ldots, (S^r_N,S^c_N)\} $ ,  $ T=\{(T^r_1,T^c_1), (T^r_2,T^c_2), \ldots, (T^r_M,T^c_M)\} $  が与えられます。

高橋君は次の操作を  $ 2 $  回まで行うことができます。

> 整数の組  $ (k^r,k^c) $  を選ぶ。 $ 1\leq i\leq N $  についてマス  $ (S^r_i+k^r,S^c_i+k^c) $  を黒く塗る。

高橋君の目標は、操作後の状態において、 $ 1\leq i\leq M $  についてマス  $ (T^r_i,T^c_i) $  がすべて黒く塗られており、それ以外のマスがすべて白く塗られている状態にすることです。  
高橋君が目標を達成できるか判定し、可能ならば操作方法を一つ出力してください。  
なお、操作回数を最小化する必要はありません。

## 输入格式

入力は以下の形式で標準入力から与えられる。

> $ N $   $ M $  $ S^r_1 $   $ S^c_1 $  $ S^r_2 $   $ S^c_2 $  $ \vdots $  $ S^r_N $   $ S^c_N $  $ T^r_1 $   $ T^c_1 $  $ T^r_2 $   $ T^c_2 $  $ \vdots $  $ T^r_M $   $ T^c_M $

## 输出格式

目標を達成することが不可能ならば  $ -1 $  を出力せよ。  
可能ならば  $ 1 $  行目に操作回数  $ X $  ( $ 0\leq X\leq 2 $ ) を出力し、その下に  $ X $  行出力せよ。  
 $ (i+1) $  行目  $ (1\leq i\leq X) $  には  $ i $  回目の操作において選ぶ整数  $ k^r,k^c $  を空白区切りで出力せよ。

目標を達成する操作方法が複数存在する場合、どれを出力してもよい。

## 样例

### 样例输入 #1

```text
3 5
2 1
1 2
2 3
1 3
2 2
3 1
2 4
3 3
```

### 样例输出 #1

```text
2
0 1
1 0
```

### 样例输入 #2

```text
2 3
1 1
1 2
1 1
1 2
2 1
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
5 9
1 1
1 2
1 3
1 4
2 1
1 1
1 2
1 3
1 4
1 5
1 6
2 1
2 2
2 3
```

### 样例输出 #3

```text
-1
```

## 提示

### Sample Explanation 1

$ S=\{(2,1),(1,2),(2,3)\} $ ,  $ T=\{(1,3),(2,2),(3,1),(2,4),(3,3)\} $  です。  
マス  $ (2,1),(1,2),(2,3) $  を図示したものが左下、マス  $ (1,3),(2,2),(3,1),(2,4),(3,3) $  を図示したものが右下です。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc487_d/6af3360527b3e9af74d70350c8d61ace1208d9a75c1fdcacdb20c9f9044f6392.png)

まず、 $ (k^r,k^c)=(0,1) $  として操作を行うと、左下の図の赤色の部分が塗られます。  
次に、 $ (k^r,k^c)=(1,0) $  として操作を行うと、右下の図の青および紫色の部分が塗られます。紫色のマスはすでに  $ 1 $  回目の操作で塗られていた場所であることを表します。  
 $ 2 $  回の操作の後で、マス  $ (1,3),(2,2),(3,1),(2,4),(3,3) $  のみが塗られているため、これは条件をみたす出力例の  $ 1 $  つです。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc487_d/fb8fc0dd76507602336507b4121437317753367c8aff11714a049b04f24f09be.png)

### Sample Explanation 3

$ 2 $  回以下の操作で条件をみたすように塗ることはできないため、  $ -1 $  を出力します。

### Constraints

- $ 1 \leq N \leq 2\times 10^5 $
- $ 1 \leq M \leq 2\times 10^5 $
- $ 1 \leq S^r_i,S^c_i \leq 10^6 $
- $ 1 \leq T^r_i,T^c_i \leq 10^6 $
- $ (S^r_i,S^c_i) $  はすべて異なる。
- $ (T^r_i,T^c_i) $  はすべて異なる。
- 入力はすべて整数

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_abc487_d [ABC487D] STL 大法好

- 作者：FlowerAccepted（UID 1023732）
- 发布时间：2026-12-06 00:49
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/yd1joils

# 0x00 前言

> STL 大法好！可是别忘记给红黑树浇水哦～

这无疑是一道思维佳题。我对这题很感兴趣，并且此时题解区还未有详细带证明的题解，遂发一篇。

# 0x01 思路

做法是直觉支配的，而仍可讲讲怎么来的。

首先题意是给一个 mask $S$，要求从原来的位置平移两次，两次平移后覆盖过的方块集合为 $T$，并且构造。

首先我们约定把题目中的所有 $(X^r,X^c)$ 对（包括那一堆点和 $k$ 之类的量）都看作向量，这样就可以方便的对他们加减法了。

初中时我们学习过平移。平移有对应点，拿它搞事的时候首要做的事之一就是找到一关键的对应点去平移，如线段端点、圆心等。这俩分别是线段最头上、圆最中间的点。

那么我们考虑本题中什么可以获此殊遇，使得 $S$ 以这两对特殊点为对应点的平移后图形的集合恰好严格等于 $T$。

我们瞎选一个全序啊，比如按行从上到下为第一关键字，列从左到右为第二关键字，从小到大——真随随便便瞎选的，只要它符合以下条件：

1. 符合全序的定义，即拥有反对称性、传递性与完全性。在大多数情况中，一个地球人在这题想到排序后第一个想法都符合这个约束。

   但注意是它不能仅仅是个偏序，否则没有唯一的最小最大值，对应点自然无法确定。
   
   比如  
    ![image.png](https://cdn.luogu.com.cn/upload/image_hosting/4ioa28r8.webp)  
   如果按照从左到右、从上到下的偏序，则无法确定标 1 的格子更小还是标 2 的格子更小。
2. 与平移变换兼容，即对向量集合做加法前后得到的新集合内部排序结果一致，形式化的，对于点集 $S$ 与任意合题意平移向量 $k$，
   $$\forall p\in S,\Rightarrow \operatorname{rank}_{S}(p)=\operatorname{rank}_{S+k}(p+k)$$
   其中 $\operatorname{rank}$ 是元素在集合中的排名，$S+k$ 表示 $S$ 中每个元素加上 $k$，也就是顺着 $k$ 平移。
   
   所以如果你按照行号奇数偶数为第一关键字、列从上到下为第二关键字、行从左到右为第三关键字就是不行的，因为只要左右平移奇数个长度那么图形排序后前后两部分就会颠倒过来，就不是与平移变换兼容的了（奇数行在先、偶数行在后变成了奇数行在后、偶数行在前）。

选完排序规则之后即可使用 `std::set` 维护有序集合 $S$，然后点和平移向量刚好可以用 `std::pair` 存储，它内置了一个符合要求的比较——先比较第一维大小，再比较第二维大小，那就爽爽用了！

我们接下来的策略是选择 $S$ 中最小的点对应 $T$ 中最小的点，$S$ 中最大的点对应 $T$ 中最大的点。可以证明，如果这种方案不可行，就不会有任何方案可行了：

:::info[证明]{open}
考虑方案其中“较小的”平移后集合 $A$（即用一个方案平移后 $\operatorname{rank}$ 相同的点进行比较，较小点对应的平移后集合）不是“本应该最小的”$S'$（即 $S$ 中最小的点对应 $T$ 中最小的点平移之后的集合），那么有两种情况：

1. $A$ 比 $S'$ 还要“小”，则 $A$ 中最小元素一定小于 $S'$ 中最小元素（“小”是这么定义的），而 $S'$ 中最小元素就是 $T$ 中最小元素，所以 $A$ 中最小元素一定不在 $T$ 内，方案中存在超出 $T$ 的元素，不合题意。
2. $A$ 比 $S'$“大”，则 $A$ 中最小元素一定大于 $S'$ 中最小元素（“大”是这么定义的），而 $S'$ 中最小元素就是 $T$ 中最小元素，所以 $T$ 中最小元素一定不在 $A$ 内，而方案中“较大的”平移后集合 $B$ 已然比 $A$ 还要大，所以 $T$ 中最小元素也一定不在 $A$ 内，故 $T$ 中有元素不在方案之内，不合题意。

那么对于 $B$ 的讨论是同理的。于是我们证明了这个选最小最大对应平移的方案就是最优方案。
:::

如果这个方案尚且满足不了与 $T$ 重合的要求，那么只可能无解了——我已经证明了如果不是这种方案，其他方案更不可能可行。

来看个类似样例的例子，黑格是 $S$，紫的和蓝的组合形成 $T$，紫的被蓝的盖住一个格子 $(3,5)$：

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/k9qwzbtn.webp)

先按照行从上到下的顺序排序，再按照列从左到右排序。

带蓝点的黑格是 $S$ 的最上面一行里最左侧的，带蓝点的蓝格是 $T$ 的最上面一行里最左侧的，所以它们形成其一组对应；  
带紫点的黑格是 $S$ 的最下面一行里最右侧的，带紫点的紫格是 $T$ 的最下面一行里最右侧的，所以它们形成又一组对应。

那么刚好都盖住了，齐矣！

---

如果你换一种排序方式，即先按照行从上到下的顺序排序，再按照列从右到左排序，最终的效果是相同的：

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/lc6rrmsp.webp)

---
那么这里留一道习题：如果允许的操作次数更多，该如何解？欢迎大家跟我探讨！

# 0x02 代码
```cpp line-numbers
#include "bits/stdc++.h"
using namespace std;
#define ch(opt, tar, ...) (tar = opt({tar, __VA_ARGS__}))
#define inlfc __attribute__((always_inline)) inline
#define isz(x) ((int)x.size())
typedef long long ll;
typedef unsigned long long ull;
typedef pair<int, int> pii;

inlfc pii operator - (pii x, pii y) {
    return {x.first - y.first, x.second - y.second};
}

inlfc pii operator + (pii x, pii y) {
    return {x.first + y.first, x.second + y.second};
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    int n, m;
    cin >> n >> m;
    set<pii> s, t, u;
    for (int i = 1; i <= n; i ++) { int r, c; cin >> r >> c; s.emplace(r, c); }
    for (int i = 1; i <= m; i ++) { int r, c; cin >> r >> c; t.emplace(r, c); }
    auto k1 = *t.begin() - *s.begin(), k2 = *prev(t.end()) - *prev(s.end()); // 容器都是开区间
    for (auto p : s) {
        u.emplace(p + k1);
        u.emplace(p + k2);
    }
    if (u != t) cout << -1; // set 可以直接比较
    else cout << "2\n" << k1.first << ' ' << k1.second <<
                  "\n" << k2.first << ' ' << k2.second;
    return 0;
}

```

---

### 题解 2：题解：AT_abc487_d [ABC487D] Two stamps

- 作者：Luke_xiao（UID 1542267）
- 发布时间：2026-12-07 19:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oyfvk3v0

## 一、题意
有一个印章，形状为点集 $S$。

在一张无限大的白纸上**最多盖两次**印章（每次可以任意平移），最后纸上被涂黑的地方恰好是点集 $T$。注意：不能多涂一个格子，也不能少涂一个格子，但两次盖章的位置可以重叠。
## 二、观察与思考
因为最多盖两次，那最后纸上的黑格子，只可能是下面几种情况：
- 一次都没盖：纸上全白，但题目说 $T$ 至少有 $1$ 个格子，所以不可能。
- 只盖一次：黑格子就是印章平移后的样子。
- 盖两次：黑格子是“第一次盖出来的”加上“第二次盖出来的”合在一起的样子。

因为题目说无需输出最小操作次数，那么就可以把“只盖一次”的情况用**盖两次在同一位置**合并。

问题在于：我们不知道每次往哪平移，也不知道 $T$ 里的哪个格子对应印章上的哪个格子。如果暴力枚举，组合太多会超时。

所以必须找一个不用猜的**突破口**。

印章 $S$ 是一堆格子。这堆格子里，总有一个**最靠左上**（行号最小，或行号一样，列号最小）的，也总有一个**最靠右下**（行号最大，或行号一样，列号最大）的。

因为盖章只是整体平移，印章内部格子的相对位置不会变，所以我们得到一个关键的性质！
- 印章上**最靠左上**的那个格子，盖出来以后，一定是这次盖出来的图案里最靠左上的格子。
- 印章上**最靠右下**的那个格子，盖出来以后，一定是这次盖出来的图案里最靠右下的格子。

目标图案 $T$ 里也有一个最靠左上的格子，这个格子一定被某一次盖章覆盖了，假设是被第一次盖章覆盖的。

那第一次盖出来的图案里，最靠左上的格子是谁？根据上一步推出的性质，就是“印章最靠左上的格子”平移之后的位置。

- 如果第一次盖出来的最左上格子，比目标图案的最左上格子还更左上，那它就跑到目标图案外面去了，不行。
- 如果它比目标图案的最左上格子更右下，那目标图案的最左上格子就不在第一次盖的图案里，和“假设被第一次盖章覆盖”矛盾。

所以目标图案最靠左上的格子，和“第一次盖出来的图案里最靠左上的格子”，必须是**同一个格子**。

第二次盖章用最靠右下的格子同理。两次盖章的**平移量就确定**了，确定后就可以反推盖的各自的位置。

候选平移量算出来了，但不代表一定对。因为可能出现有些格子跑到目标图案外面去了，或者目标图案里还有格子没被盖到。所以最后一步就是验证。

## 三、代码与时间复杂度分析
:::success[[AC](https://atcoder.jp/contests/abc487/submissions/81337089) CODE]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 2e5 + 5, inf = INT_MAX;
int n, m, cnt, sr[N], sc[N], tr[N], tc[N];
map<pair<int, int>, bool> mp; 
int main() {
	cin >> n >> m;
	int minr1, minc1, maxr1, maxc1; // 印章左上、右下极值点
	minr1 = minc1 = inf, maxr1 = maxc1 = -inf;
	for(int i = 1; i <= n; i++) {
		cin >> sr[i] >> sc[i];
        // 行号更小优先，行号相同列号更小优先
        if(sr[i] < minr1) minr1 = sr[i], minc1 = sc[i];
        else if(sr[i] == minr1) minc1 = min(minc1, sc[i]);
        // 行号更大优先，行号相同列号更大优先
		if(sr[i] > maxr1) maxr1 = sr[i], maxc1 = sc[i];
        else if(sr[i] == maxr1) maxc1 = max(maxc1, sc[i]);
	}
	int minr2, minc2, maxr2, maxc2; // 目标左上、右下极值点
	minr2 = minc2 = inf, maxr2 = maxc2 = -inf;
	for(int i = 1; i <= m; i++) {
		cin >> tr[i] >> tc[i];
		mp[{tr[i], tc[i]}] = true;
        if(tr[i] < minr2) minr2 = tr[i], minc2 = tc[i];
        else if(tr[i] == minr2) minc2 = min(minc2, tc[i]);
		if(tr[i] > maxr2) maxr2 = tr[i], maxc2 = tc[i];
        else if(tr[i] == maxr2) maxc2 = max(maxc2, tc[i]);
	}
	int r1, c1, r2, c2;
	r1 = minr2 - minr1, c1 = minc2 - minc1;
	r2 = maxr2 - maxr1, c2 = maxc2 - maxc1;
    // 验证两个平移量
	for(int i = 1; i <= n; i++) {
		int x = sr[i] + r1, y = sc[i] + c1;
        // 这个点不在目标里，说明涂到外面了
        if(mp.find({x, y}) == mp.end()) { 
            cout << -1; 
            return 0; 
        }
        // 如果这个点还没被盖到，标记它并计数
		if(mp[{x, y}]) mp[{x, y}] = false, cnt++;
		x = sr[i] + r2, y = sc[i] + c2;
        if(mp.find({x, y}) == mp.end()) { 
            cout << -1;
            return 0; 
        }
		if(mp[{x, y}]) mp[{x, y}] = false, cnt++;
	}
	if(cnt != m) cout << -1;
	else cout << "2\n" << r1 << ' ' << c1 << '\n' << r2 << ' ' << c2;
	return 0;
}
```
:::
时间复杂度 $O((N+M)\log M)$，主要花在 `map` 的存储与查询上；空间复杂度 $O(N+M)$，用在存印章和目标图案。

---

### 题解 3：题解：AT_abc487_d [ABC487D] Two stamps

- 作者：yexueWEZ（UID 1143716）
- 发布时间：2026-12-09 17:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b1kofo7u

[更好的阅读体验](https://www.luogu.com.cn/article/b1kofo7u)

这么简单的题竟然没场切……

### ~~飞升门~~ 传送门

####   [洛谷](https://www.luogu.com.cn/problem/AT_abc487_d) [AtCoder](https://atcoder.jp/contests/abc487/tasks/abc487_d) [Vjudge](https://vjudge.net/problem/AtCoder-abc487_d#author=translator:1281309:zh)

### 大致思路

将 $s$ 数组左上角和 $t$ 数组左上角匹配，$s$ 数组右下角和 $t$ 数组右下角匹配，会得到两组值，分别为 $(k^r_1,k^c_1)\ (k^r_2,k^c_2)$，对于每一个 $i\ (1\le i\le n)$，向一个 `set` 中加入 $(s^r_i+k^r_1,s^c_i+k^c_1)$ 和 $(s^r_i+k^r_2,s^c_i+k^c_2)$，最后得到的就是按照这个得到的一个涂色图，$O(m)$ 判断是否合法即可。  
总复杂度：$O(n\log n+m\log m+n+m)$。

一些细节见代码（可参照代码理解）。

### AC code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long

const int N=2e5+5;
int n,m;
struct V{
	int x,y;
	bool operator < (const V &p) const{
		if(x!=p.x)return x<p.x;
		else return y<p.y;
	}
	//重载运算符，便于排序（等价于bool cmp(V x,V y){...}） 
};
V s[N],t[N];
set<V>st;
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>s[i].x>>s[i].y;
	}
	sort(s+1,s+n+1);
	for(int i=1;i<=m;i++){
		cin>>t[i].x>>t[i].y;
	}
	sort(t+1,t+m+1);
	//输入+排序 
	
	int k1=t[1].x-s[1].x,r1=t[1].y-s[1].y,
		k2=t[m].x-s[n].x,r2=t[m].y-s[n].y;
	//计算可能的答案
	
	for(int i=1;i<=n;i++){
		st.insert((V){s[i].x+k1,s[i].y+r1});
		st.insert((V){s[i].x+k2,s[i].y+r2});
	}
	//向set中加入操作下的点 
	
	int i=1;
	for(auto it:st){
		if(it.x!=t[i].x||it.y!=t[i].y){
			cout<<"-1\n";
			return 0;
		}
		if(i<=m)i++;
		else{
			cout<<"-1\n";
			return 0;
		}
	}
	if(i!=m+1||i!=st.size()+1)cout<<"-1\n";
	else cout<<"2\n"<<k1<<" "<<r1<<"\n"<<k2<<" "<<r2<<"\n";
	//判断(k1,r1)(k2,r2)是否满足条件
	
	return 0;
}
```

---

### 题解 4：题解：AT_abc487_d [ABC487D] Two stamps

- 作者：ALEEN_OvO（UID 1862680）
- 发布时间：2026-12-07 22:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qfiyzy0s

嗯我又来写题解了。

注意到它最多只能移动两次，而且一定是 `S` 里面坐标字典序最小的挪到 `T` 里面坐标字典最小的，同理，`S` 里面坐标字典序最大的挪到 `T` 里面坐标字典最大的。

因此对数组排个序，算一下坐标，然后记录一下挪完以后哪些点被走过，再检查一下是否符合条件即可。

:::success[AC code]{open}
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 2e5 + 5;
int n, m;
int ki1, ki2, kx1, kx2;
map<pair<int, int>, bool> mp;
struct node
{
	int x, y; 
}s[N], t[N];
bool cmp(node x, node y)
{
	if(x.x != y.x) return x.x < y.x;
	else return x.y < y.y;
}
signed main()
{
//	freopen("xxx.in", "r",  stdin);
//	freopen("xxx.out", "w", stdout);
	cin >> n >> m;
	for(int i = 1; i <= n; i++)
	{
		cin >> s[i].x >> s[i].y;
	}
	sort(s + 1, s + n + 1, cmp);
	for(int i = 1; i <= m; i++)
	{
		cin >> t[i].x >> t[i].y;
	}
	sort(t + 1, t + m + 1, cmp);
	ki1 = t[1].x - s[1].x;
	ki2 = t[1].y - s[1].y;
	kx1 = t[m].x - s[n].x;
	kx2 = t[m].y - s[n].y;
	for(int i = 1; i <= n; i++)
	{
		mp[{s[i].x + ki1, s[i].y + ki2}] = 1;
		mp[{s[i].x + kx1, s[i].y + kx2}] = 1;
	}
	for(int i = 1; i <= m; i++)
	{
		if(mp.find({t[i].x, t[i].y}) == mp.end()) 
		{
			cout << -1 << "\n";
			return 0;
		}
	}
	if(mp.size() != m)
	{
		cout << -1 << "\n";
	}
	else
	{
		cout << 2 << "\n";
		cout << ki1 << " " << ki2 << "\n";
		cout << kx1 << " " << kx2 << "\n";
	}
	return 0;
}

```
:::

---

### 题解 5：题解：AT_abc487_d Two stamps

- 作者：abc5172（UID 1934562）
- 发布时间：2026-12-05 22:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/iu9ecwn3

# 题解：[AT_abc487_d](https://atcoder.jp/contests/abc487/tasks/abc487_d) Two stamps
## 前言
::::info
本题解主要是为了记录赛时思路，做法应该不够简洁。但是正确性和复杂度是没有问题的，个人认为应该比较好理解。
::::
## 思路
本题你可以理解为给你一个印章，问能不能至多印两次印出某幅图案（下文中印章指原题的 $S$ 集合，图案指原题的 $T$ 集合）。

这里借用下样例 $1$ 解释附的图帮助理解。
![image.png](https://cdn.luogu.com.cn/upload/image_hosting/hnqjgmic.webp)
我们很容易得到一个结论，如果想用一次印章盖出某一块图案，这块图案的左上角，一定是印章平移之后的左上角。反证：假如这个左上角不是印章里的左上角，那么印章平移后就会有一个点跑到更左上方，也就是图案以外的地方，不合法。所以我们直接拿角落作为一个固定点。

这样我们确定了左上角，剩下的只需要枚举印章的每个点，然后在图案中找有没有一样的。如果图案中有，但是印章没有的点可以暂时不管。如果是印章有，图案没有的点出现，那么代表无法印成这个图案。因为我们刚刚是对齐了左上角的，印章的位置已经确定，但是这样印印到了不该印的地方，所以肯定不行。至于题目需要算的 $(k^r,k^c)$，只需要算出两个左上角的点相差的距离就行。

枚举完印章的每个点，这样就印完一次了。考虑第二次，首先，有了第一次的经验，我们知道肯定是要找到一个角落。如果第一次盖章之后还有没覆盖完的点，剩下这些点组成的集合，它自己也有一个角落；同理，这个角落也必须是第二次盖章的印章点。这里还有一个特别的问题要考虑，如果找到的角落是已经印过的怎么办？那就跳过！直到找到图案中某个角落还没印过。

## 复杂度
时间复杂度：主要是排序找角落的过程，$O(n\log n+m\log m)$，常数应该会比正解要劣很多，不过够用。
## AC Code

有点长，中间有部分冗余逻辑。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int maxn=2e5+5;
struct P{
	int x,y,id;
}s[maxn],t[maxn];
bool cmp1(P a,P b){
	if (a.x!=b.x)
		return a.x<b.x;
	return a.y<b.y;
}
bool cmp2(P a,P b){
	if (a.x!=b.x)
		return a.x>b.x;
	return a.y<b.y;
}
bool cmp3(P a,P b){
	if (a.x!=b.x)
		return a.x>b.x;
	return a.y>b.y;
}
bool cmp4(P a,P b){
	if (a.x!=b.x)
		return a.x<b.x;
	return a.y>b.y;
}//分别是找四个角落的排序
bool vis[maxn];
int main(){
	int n,m;
	cin >> n >> m;
	for (int i=1;i<=n;i++)
		cin >> s[i].x >> s[i].y;
	for (int i=1;i<=m;i++)
		cin >> t[i].x >> t[i].y,t[i].id=i;
	sort(s+1,s+n+1,cmp1);
	sort(t+1,t+m+1,cmp1);
	int x=t[1].x,y=t[1].y,x2=s[1].x,y2=s[1].y; //排序后第一个点就是整个图形的角落
	vis[t[1].id]=1;
	int ansx1=x-x2,ansy1=y-y2; //算出偏移
	for (int i=2,j=2;i<=n;i++){
		while (j<=m){ //找到匹配的点
			if (t[j].x-x==s[i].x-x2&&t[j].y-y==s[i].y-y2) //如果匹配，到角落的距离一定相等。
				break;
			j++;
		}
		vis[t[j].id]=1;
		if (j>m){
			cout << -1;//没找到就不能印出
			return 0;
		}
	}
	if (n==m) {//如果1次就够了就不用跑后面的了
		cout << 1 << '\n';
		cout << ansx1 << ' ' << ansy1 << '\n';
		return 0;
	} //逻辑和上面一样，只需要复制粘贴改一两个数就行
	sort(s+1,s+n+1,cmp2);
	sort(t+1,t+m+1,cmp2);
	if (!vis[t[1].id]){
		int x=t[1].x,y=t[1].y,x2=s[1].x,y2=s[1].y;
		vis[t[1].id]=1;
		int ansx2=x-x2,ansy2=y-y2;
		for (int i=2,j=2;i<=n;i++){
			while (j<=m){
				if (t[j].x-x==s[i].x-x2&&t[j].y-y==s[i].y-y2)
					break;
				j++;
			}
			vis[t[j].id]=1;
			if (j>m){
				cout << -1;
				return 0;
			}
		}
		for (int i=1;i<=m;i++){
			if (!vis[t[i].id]){
				cout << -1;
				return 0;
			}
		}
		cout << 2 << '\n';
		cout << ansx1 << ' ' << ansy1 << '\n';
		cout << ansx2 << ' ' << ansy2;
		return 0;
	}
	sort(s+1,s+n+1,cmp3);
	sort(t+1,t+m+1,cmp3);
	if (!vis[t[1].id]){
		int x=t[1].x,y=t[1].y,x2=s[1].x,y2=s[1].y;
		vis[t[1].id]=1;
		int ansx2=x-x2,ansy2=y-y2;
		for (int i=2,j=2;i<=n;i++){
			while (j<=m){
				if (t[j].x-x==s[i].x-x2&&t[j].y-y==s[i].y-y2)
					break;
				j++;
			}
			vis[t[j].id]=1;
			if (j>m){
				cout << -1;
				return 0;
			}
		}
		for (int i=1;i<=m;i++){
			if (!vis[t[i].id]){
				cout << -1;
				return 0;
			}
		}
		cout << 2 << '\n';
		cout << ansx1 << ' ' << ansy1 << '\n';
		cout << ansx2 << ' ' << ansy2;
		return 0;
	}
	sort(s+1,s+n+1,cmp4);
	sort(t+1,t+m+1,cmp4);
	if (!vis[t[1].id]){
		int x=t[1].x,y=t[1].y,x2=s[1].x,y2=s[1].y;
		vis[t[1].id]=1;
		int ansx2=x-x2,ansy2=y-y2;
		for (int i=2,j=2;i<=n;i++){
			while (j<=m){
				if (t[j].x-x==s[i].x-x2&&t[j].y-y==s[i].y-y2)
					break;
				j++;
			}
			vis[t[j].id]=1;
			if (j>m){
				cout << -1;
				return 0;
			}
		}
		for (int i=1;i<=m;i++){
			if (!vis[t[i].id]){
				cout << -1;
				return 0;
			}
		}
		cout << 2 << '\n';
		cout << ansx1 << ' ' << ansy1 << '\n';
		cout << ansx2 << ' ' << ansy2;
		return 0;
	}
	cout << -1;
	return 0;
}
```

## 后记
::::info[]
比赛时中途跑去玩了，留了时间写这题。写完剩30s，10s测样例，测完发现输入都没读完，原来是 `for (int i=1;i<=m;i++)` 写成 `for (int i=1;i<=n;i++)`，改回来后就结束了。

结果喜提600pts……😭😭
![屏幕截图 2026-12-05 215759.png](https://cdn.luogu.com.cn/upload/image_hosting/fumd0qel.webp)

::::

---

### 题解 6：题解：AT_abc487_d [ABC487D] Two stamps

- 作者：Fume_shroom（UID 1632136）
- 发布时间：2026-12-08 17:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zps0du2u

## 思路

为了方便不使用题目中上标的表示法，用数对。

设最终答案为 $k_1=(x_1,y_1),k_2=(x_2,y_2)$。

将 $S,T,k$ 按同一关键字（如下文代码中的 `cmp`）排序。

因为在所有 $S_i$ 加上 $k_1$ 即 $T$ 中属于第一次印章的部分位置关系与 $S$ 相同，该是第一个还是第一个，所以 $S_1+k_1=T_1$。于是就有 $k_1=T_1-S_1$，确定了答案之一。

同理，$k_2=T_m-S_n$。所有答案都确定了，全部输出就可以了。

需要注意以下几点：

1. 在 $m<n$ 时应输出 $-1$。
2. 求出 $k_1$ 与 $k_2$ 后应该验证可行性。由于直接标记再枚举有点慢可以用 map 存储所有 $T_i$。对于 $k_1,k_2$ 分别判断在这两个位置拓章后覆盖 $T$ 的个数，如果其中一个 $<n$ 就输出 $-1$。

时间复杂度：$O(n\log n+m\log m)$。

## 代码

不想吃罚时，于是写了 $m=n$ 的特判。

```cpp
#include <iostream>
#include <algorithm>
#include <map>
#define int long long
using namespace std;
struct rc{int r,c;};
int n,m;
rc s[200005],t[200005];
bool cmp(rc rc1,rc rc2){
	if(rc1.r!=rc2.r) return rc1.r<rc2.r;
	else return rc1.c<rc2.c;
}
map<pair<int,int>,bool> mp,vis; 
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>s[i].r>>s[i].c;
	for(int i=1;i<=m;i++) cin>>t[i].r>>t[i].c,mp[{t[i].r,t[i].c}]=true;
	sort(s+1,s+n+1,cmp);
	sort(t+1,t+m+1,cmp);
	if(m<n){
		cout<<-1;
		return 0;
	}
	if(m==n){
		int x=t[1].r-s[1].r,y=t[1].c-s[1].c,cnt=0;
		for(int i=1;i<=n;i++){
			if(mp[{s[i].r+x,s[i].c+y}]) ++cnt;
		}
		if(cnt!=n) cout<<-1;
		else cout<<1<<'\n'<<x<<" "<<y;
		return 0;
	}
	int xa=t[1].r-s[1].r,ya=t[1].c-s[1].c,xb=t[m].r-s[n].r,yb=t[m].c-s[n].c,cnta=0,cntb=0;
	for(int i=1;i<=n;i++){
		if(mp[{s[i].r+xa,s[i].c+ya}]) ++cnta,vis[{s[i].r+xa,s[i].c+ya}]=true;
		if(mp[{s[i].r+xb,s[i].c+yb}]) ++cntb,vis[{s[i].r+xb,s[i].c+yb}]=true;
	}
	for(int i=1;i<=m;i++){
		if(!vis[{t[i].r,t[i].c}]){
			cout<<-1;
			return 0;
		}
	}
	if(cnta!=n||cntb!=n) cout<<-1;
	else cout<<2<<'\n'<<xa<<" "<<ya<<'\n'<<xb<<" "<<yb<<'\n';
	return 0;
}
```

---

### 题解 7：题解：AT_abc487_d [ABC487D] Two stamps

- 作者：banglee（UID 681292）
- 发布时间：2026-12-07 20:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zrblgeej

很好的一道题。

## 思路

为了方便比较，对于两个坐标 $(x_1,y_1)$ 和 $(x_2,y_2)$，我们规定先比行坐标 $x$，相同再比列坐标 $y$（即字典序）。

由不等式的基本性质得，$A<B \implies A+v<B+v$。

由这个式子我们可以得到两个结论：
1. $\min(S+v)=\min(S)+v$；
2. $\max(S+v)=\max(S)+v$。

假设存在解，两个平移向量分别为 $v_1,v_2$，因为两次平移的顺序不影响最终的结果，我们不妨钦定字典序小的为 $v_1$。

我们最终拼成的为 $T=(S+v_1) \cup (S+v_2)$。那么，$\min(T)$ 是怎么得到的呢？

展开一下：

$$
\begin{aligned}
\min(T)&=\min(\min(S+v_1),\min(S+v_2)) \\
&=\min(\min(S)+v_1,\min(S)+v_2) \\
&=\min(S)+\min(v_1,v_2)
\end{aligned}
$$

哎，我们不是已经钦定了 $v_1 \le v_2$ 了吗？所以我们将式子变形一下可以得到：

$$
v_1=\min(T)-\min(S)
$$

$v_2$ 的求法同理。

此时 $v_1,v_2$ 都已经确定了，所以我们只需要按照题意模拟判断合法性然后输出即可。

时间复杂度为 $O(N \log N+M \log M)$。

## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define pii pair<int,int>
const int maxn=2e5+5;
pii operator +(pii x,pii y) {
    return {x.first+y.first,x.second+y.second};
}
pii operator -(pii x,pii y) {
    return {x.first-y.first,x.second-y.second};
}
int n,m;
signed main() {
    ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
    cin>>n>>m;
    vector<pii> a(n),b(m);
    for (int i=0;i<n;i++)
        cin>>a[i].first>>a[i].second;
    for (int i=0;i<m;i++)
        cin>>b[i].first>>b[i].second;
    sort(a.begin(),a.end());
    sort(b.begin(),b.end());
    pii v1=b[0]-a[0],v2=b[m-1]-a[n-1];
    vector<pii> p;
    for (int i=0;i<n;i++) {
        p.push_back(a[i]+v1);
        p.push_back(a[i]+v2);
    }
    sort(p.begin(),p.end());
    p.erase(unique(p.begin(),p.end()),p.end());
    if (p==b) {
        if (v1==v2) cout<<"1\n"<<v1.first<<" "<<v1.second;
        else cout<<"2\n"<<v1.first<<" "<<v1.second<<'\n'<<v2.first<<" "<<v2.second;
    }
    else cout<<-1;
    return 0;
}
```

---

### 题解 8：题解：AT_abc487_d [ABC487D] Two stamps

- 作者：hanyu0722（UID 937522）
- 发布时间：2026-12-08 21:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xjurv2c0

人类智慧题。

### 题目大意

我们这样理解题面：给你两块一模一样的足够大的玻璃板，上面有图案。这两块玻璃板都叫做**原有板**。同时也给你一块有图案的玻璃板叫做**目标板**。原有板的图案是 $N$ 个涂黑的方格，目标板的图案是 $M$ 个涂黑的方格，并告知你这些方格的坐标。现在询问，是否有一种把两块给定板重合起来的方案，使得它们和目标板效果一样。

### 题目解法

我们运用注意力，发现目标板左上角的黑色格，一定能和一块原有板的左上角黑色格匹配上。同理，目标板右下角的黑色格，也一定能和一块原有板的右下角黑色格匹配。这里说的“左上”，指的是以 $x$ 为第一关键字，以 $y$ 为第二关键字，排序后最靠前的，“右下”同理。

这样的话，我们就得到了两组原有板与目标板的对应关系。并且这两组对应关系分别对应两块不同的原有板。于是我们就得到了对应关系，再检查是否能匹配上即可。可以用 set。

时间复杂度大致为 $\mathcal{O}(N\log N)$。

说的可能有点不清楚，具体看代码。

::::info[代码]

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long 
#define N 200005 
int n,m;
struct node{int x,y;} a[N],b[N];
bool cmp(node x,node y){
	if (x.x==y.x) return x.y<y.y;
	else return x.x<y.x;
}
set <int> s;
int f(int x,int y){
	return x*1000001+y;
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
	
	cin>>n>>m;
	for (int i=1;i<=n;i++) cin>>a[i].x>>a[i].y;
	for (int i=1;i<=m;i++) cin>>b[i].x>>b[i].y;
	sort(a+1,a+1+n,cmp),sort(b+1,b+1+m,cmp);
	int dx1=b[1].x-a[1].x,dy1=b[1].y-a[1].y;
	int dx2=b[m].x-a[n].x,dy2=b[m].y-a[n].y;
	for (int i=1;i<=n;i++) s.insert(f(a[i].x+dx1,a[i].y+dy1)),s.insert(f(a[i].x+dx2,a[i].y+dy2));
	if (s.size()!=m) return cout<<-1,0;
	for (int i=1;i<=m;i++){
		if (s.count(f(b[i].x,b[i].y))) continue;
		return cout<<-1,0;
	}
	cout<<"2\n";
	cout<<dx1<<" "<<dy1<<"\n";
	cout<<dx2<<" "<<dy2<<"\n";
	return 0; 
}
```

::::

---

### 题解 9：题解：AT_abc487_d [ABC487D] Two stamps

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-12-07 07:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1vjz4fzl

我是傻逼。

设 $S$ 集合中字典序（以 $x$ 坐标为第一关键字，$y$ 坐标为第二关键字排序）最小为 $(a_S,b_S)$，最大为 $(c_S,d_S)$。$T$ 集合中字典序最小为 $(a_T,b_T)$，最大为 $(c_T,d_T)$。

唯一的解为 $(a_T-a_S,b_T-b_S)$ 和 $(c_T-c_S,d_T-d_S)$。使用 set 判定即可。

时间复杂度 $O(n \log n)$。

https://atcoder.jp/contests/abc487/submissions/81321791

---

