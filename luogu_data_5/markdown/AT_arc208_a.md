# AT_arc208_a [ARC208A] Bitwise OR Game

- 难度：提高+/省选−（difficulty=5）
- 标签：博弈论, 位运算, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc208_a

## 题目描述

有 $N$ 堆石子，第 $i(1\le i\le N)$ 堆有 $A_i$ 颗石子。

Alice 和 Bob 将用这些石子玩如下的游戏：
- 从 Alice 开始，两名玩家轮流进行操作。
- 每当一个玩家进行操作时，他需要选择一个非空石堆，并从其中移出一个或更多石子。操作的玩家操作时不能改变所有石堆石子个数的按位 $\text{OR}$。

首先不能操作的玩家输。

两名玩家都使用最佳策略，求哪名玩家获胜。

有 $T$ 组数据，你需要分别求解。


::::info[什么是按位 $\text{OR}$？]
非负整数 $A,B$ 的按位 $\text{OR}$，$A\operatorname{OR}B$，定义如下：
- 将 $A\operatorname{OR}B$ 以二进制形式写出，$2^k(k\ge 0)$ 处的二进制位上为 $1$ 当且仅当 $A,B$ 的二进制形式的 $2^k$ 处中至少一个为 $1$，否则为 $0$。

例如，$3\operatorname{OR}5=7$（二进制下为 $011\operatorname{OR}101=111$）。\
一般地，$k$ 个非负整数 $p_1,p_2,p_3,\cdots,p_k$ 的按位 $\text{OR}$ 定义为 $(\cdots((p_1\operatorname{OR}p_2)\operatorname{OR}p_3)\operatorname{OR}\cdots\operatorname{OR}\cdots p_k)$，可以证明它的值和 $p_1,p_2,p_3,\cdots,p_k$ 的顺序无关。
::::

## 输入格式

第一行一个整数 $T$，表示数据组数。

对于每组数据，第一行一个整数 $N$。

第二行 $N$ 个整数 $A_1,A_2,\cdots,A_N$。

## 输出格式

对于每组数据，如果 Alice 获胜则输出一行 `Alice`，如果 Bob 获胜则输出一行 `Bob`。

## 样例

### 样例输入 #1

```text
4
3
3 4 6
3
7 7 7
3
9 3 5
10
1 9 1 3 7 9 10 9 7 3
```

### 样例输出 #1

```text
Alice
Bob
Bob
Alice
```

## 提示

**数据范围**

- $1\le T\le 10^5$
- $2\le N\le 2\times 10^5$
- $N$ 的和最大为 $2\times 10^5$。
- $1\le A_i\le 10^9$
- 所有输入值均为整数。

**样例解释**

对于第一组数据：

初始时，所有石堆石子个数的按位 $\text{OR}$ 为 $3\operatorname{OR}4\operatorname{OR}6=7$。

Alice 可以执行的操作如下：

- 从第一堆中移出两颗石子。
- 从第二堆中移出一颗或更多石子。
- 从第三堆中移出一颗或更多石子。

如果 Alice 从第一堆中移出一颗石子，所有石堆石子个数的按位 $\text{OR}$ 将变为 $2\operatorname{OR}4\operatorname{OR}6=6$。因此，Alice 不能执行此操作。

如果 Alice 从第三堆中取出六颗石子，Bob 在下一步中将无法执行任何操作。因此，两名玩家都执行最优策略时的赢家是 Alice。

由 @[chenxi2009](/user/1020063) 翻译。

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：The solution of「[ARC208A] Bitwise OR Game」

- 作者：wendywan（UID 1357680）
- 发布时间：2025-12-13 09:45
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/p5ggqs0u

# $\textup{[ARC208A] Bitwise OR Game}$

[luogu](https://www.luogu.com.cn/problem/AT_arc208_a) [ATcoder](https://atcoder.jp/contests/arc208/tasks/arc208_a)

博弈论思维好题。

---

## $\textup{Description}$

两堆石子，两人每次轮换在一堆中取任意多个，要求是总石子按位或始终不变。

问最优策略下赢家。

---

## $\textup{Solution}$

:::success[$\textup{Conclusion.}$]

统计出总石堆每位或的值 $c_i$，当初始状态中 $c$ 序列中有偶数，则先手胜。

反之，后手胜。

为了更方便地实现，我们将结论可以转化成每个石子个数或起来是否等于异或和。

:::

::::info[$\textup{Proof.}$]

#### 性质1：

当我们要改变 $c$ 序列中一堆的奇偶性时，可以理解为当前要操作的 $c_i$ 往序列后“摊开”，即使得 $i$ 后面数增大从而减少 $c_i$。

注意此处不能往前摊，因为石子只能少不能多。

:::warning[过程模拟]
比如当前序列长这样：

`1 1 3 1`

可以通过操作变成：

`1 1 2 2`

实现了如上所说往后摊开的过程。

:::

#### 性质2：

发现如果初始序列全为 $1$，那么直接输了。

推广到全是奇数的情况，我们无论如何摊，给到对方后给回自己的一定全为奇数，此时输了。

而只要初始序列有偶数，我们操作后可以使得给到对方的序列全为奇数。

于是只需要看初始状态是否为纯奇数即可。

::::

---

:::success[[$\textup{Code}$](https://atcoder.jp/contests/arc208/submissions/71640433)]

```cpp
#include<bits/stdc++.h>
using namespace std;
int T, N, a, tot1, tot2;
int main(){
    cin >> T;
    while( T -- ){
        cin >> N;
        tot1 = 0, tot2 = 0;
        for( int i = 1; i <= N; i ++ )
            cin >> a, tot1 ^= a, tot2 |= a;
        cout << ( tot1 != tot2 ? "Alice" : "Bob" ) << endl;
    }
    return 0;
}
```

:::

---


:::info[$\textup{Last}$]
审核管理员辛苦了，如果您有什么看不懂、~~我太弱了所以~~讲错了的地方，请您在评论区指出或[找我](https://www.luogu.com.cn/chat?uid=1357680)，我会一定解答并且修改本题解。

如果您觉得本文写的还不错，那可以留个赞吗?

QWQ。

谢谢你看到这里~
:::

---

### 题解 2：题解 [ARC208A] Bitwise OR Game

- 作者：cjh20090318（UID 577880）
- 发布时间：2025-10-16 20:03
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/1nx5tc7j

非常好博弈论。

## 分析

为了保持位或值不变，只考虑为 $1$ 的位，剩下的不用管，如果为 $0$ 的位因为限制也不会变为 $1$。

设 $c_i$ 表示第 $i$ 位上现在有多少个数为 $1$。

必败局面是所有的 $c_i=1$，也就是说，只需要保持让对方操作的 $c_i$ 全为奇数，那么局面一定会衰减为必败局面。

对于非全奇数局面，一定有一种方式将其操作为全奇数局面：

- 找到最大的 $k$ 满足 $c_k$ 为偶数，必有一个数大于等于 $2^k$。
- 将第 $k$ 位置为 $0$，此时 $c_k$ 为奇数。
- 低于 $k$ 的位可以任取 $0$ 或 $1$，因为小于原数，可以任意改变奇偶性使其满足全为奇数。

同理，对于全奇数局面，至少会破局出一个偶数。

综上所述，结论为：所有 $c_i$ 为奇数时先手必败，否则先手必胜。

简单地来说：位异或值等于或值时先手必败，否则先手必胜。

时间复杂度 $O(\sum n)$。

## 代码

```cpp
//the code is from chenjh
#include<cstdio>
using namespace std;
int n,x,o;
void solve(){
	scanf("%d",&n),x=o=0;
	for(int i=1,a;i<=n;i++) scanf("%d",&a),x^=a,o|=a;
	puts(x==o?"Bob":"Alice");
}
int main(){
	int T;scanf("%d",&T);
	while(T--) solve();
	return 0;
}
```

---

### 题解 3：题解：AT_arc208_a [ARC208A] Bitwise OR Game

- 作者：zyn0309（UID 864310）
- 发布时间：2025-10-22 09:51
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/x6t0ocnn

[题目传送门](https://www.luogu.com.cn/problem/AT_arc208_a)

首先考虑一下这个和正常 Nim 游戏有啥区别。

其实就是每个出现过的二进制位要留一个，表现在 Nim 游戏上就是把所有石子堆异或起来的时候要把出现了的二进制位取反。

转化之后就和正常的 Nim 游戏一样了，权值不为 $0$ 则先手胜，否则后手胜。

[submission](https://atcoder.jp/contests/arc208/submissions/70340598)

---

### 题解 4：题解：AT_arc208_a [ARC208A] Bitwise OR Game

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-10-18 01:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/p8688c97

这个，无论怎么看都和最基本的 nim 游戏差不太多吧 /yun

---

考虑最普通的 nim 游戏情况，必胜方总是想方设法的让异或和为 $0$，所以事实上只在乎二进制位。

但现在有一些二进制位被定死了。

但其实观察其对异或和的影响，无论哪个数字的该二进制位被定死其实并无差别。

那不就等于先操作了一步把这些位扔掉吗？

于是答案就是异或和异或上或和丢进板子 nim 游戏的结果。

赛时 5min 就写出来了。

```cpp
#include<bits/stdc++.h>
#define mk make_pair
#define pb push_back
#define mod 998244353
#define int long long
using namespace std;
int a[200005];
void solve(){
    int n;
    cin>>n;
    int sum1=0,sum2=0;
    for(int i=1;i<=n;i++)
    cin>>a[i],sum1|=a[i],sum2^=a[i];
    sum2^=sum1;
    if(sum2)puts("Alice");
    else puts("Bob");
}
signed main(){
    int t=1;
    cin>>t;
    while(t--)solve();
    return 0;
}
//「你说谁被恋爱搞得满脑子打结还喜欢自我牺牲啊！」
```

---

### 题解 5：[ARC208A] Bitwise OR Game 题解

- 作者：linjunye（UID 745970）
- 发布时间：2025-10-17 18:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/c46zz7zq

我们回想起学过的 Nim 游戏。

一般的 Nim 游戏就是先手不断让一个数 $x$ 变成另一个数 $y$，使得接下来的 $n$ 个数的异或和为 $0$，而后手一定要选数使得异或和不为 $0$，这样先手必然会取光，后手输。

我们把它带入这道题做一下。我们发现，每一位必然需要留下一个 $1$。那么我们把这些 $1$ 扣掉，就又变成了普通的 Nim 游戏。所以，如果按位或和等于异或和，先手必败；否则，先手必胜。证明可以感性参考一般 Nim 游戏的证明。

代码很短。好像这一场 ARC 前三题都很短？

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
mt19937_64 rnd(chrono::system_clock::now().time_since_epoch().count());
const int N=1000010;
int n;
int a[N];
void solve(){
	cin>>n;
	int x=0,y=0;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		x|=a[i];
		y^=a[i];
	}
	if((x^y)==0)cout<<"Bob\n";//x^y==0 就是 x==y
	else cout<<"Alice\n";
    return;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
    int Tc=1;
    cin>>Tc;
    while(Tc--)solve();
	return 0;
}
/*

*/
```

---

### 题解 6：题解：AT_arc208_a [ARC208A] Bitwise OR Game

- 作者：GCSG01（UID 1032267）
- 发布时间：2026-11-22 17:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xnlq6h4k

## Sol

简单的博弈论。

这个和正常 Nim 游戏的唯一区别就是每个出现过的二进制位要留一个。

那么记录 $s$ 表示所有石堆的按位或。

则添加一堆个数为 $s$ 的石堆之后做普通 Nim 游戏即可。

考虑选了这一堆的若干石子**等价**于将原来某个等数量的决策反悔掉了，因此保证了按位或不变。

## Code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+5;
int n,a[N];
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	int T;cin>>T;
	while(T--){
		cin>>n;
		int sum=0;
		for(int i=1;i<=n;i++)cin>>a[i],sum|=a[i];
		for(int i=1;i<=n;i++)sum^=a[i];
		cout<<(!sum?"Bob\n":"Alice\n");
	}
}
```

---

### 题解 7：题解：AT_arc208_a [ARC208A] Bitwise OR Game

- 作者：CommandSR（UID 844860）
- 发布时间：2026-08-29 08:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kbhuw6em

## Solution

首先需要知道普通的 Nim 游戏（也就是没有这个按位或的限制）是什么原理。

大概就是异或和为 $0$ 时，经过操作一定使得异或和非 $0$，异或和非 $0$ 时，总有一种方案使得异或和为 $0$。因此能控制操作后异或和为 $0$ 的获胜。

这个题加的限制是原先有 $1$ 的位最后需要有且仅有一个 $1$。所有最后可达的局面异或和（等于原先所有数或和）都是相同的，记为 $s$。那么这相当于把原先 Nim 游戏的“异或和为 $0$”改为了“异或和为 $s$”。

因此异或和等于或和就是 `Bob` 赢，否则就是 `Alice` 赢。

## Code

```cpp
#include<bits/stdc++.h>
int main(){
	int T;std::cin>>T;
	while(T--){
		int n,s1=0,s2=0;std::cin>>n;
		while(n--){
			int x;std::cin>>x;
			s1|=x,s2^=x;
		}std::cout<<(s1!=s2?"Alice\n":"Bob\n");
	}return 0;
}
```

---

### 题解 8：题解：AT_arc208_a [ARC208A] Bitwise OR Game

- 作者：xzy_sf（UID 780320）
- 发布时间：2025-10-22 09:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fsl1w1jn

注意到，如果把保持或值一致的条件删掉，这就是个 Nim 游戏。

对于 Nim 游戏，它的最终状态是所有堆清 $0$ ，必胜的条件是堆数异或和为 $0$。

而这里，它的最终状态就是每一位原来有 $1$ 的地方，到最后有且只有一个 $1$ 存在。

因此，对 Nim 和进行一个变式，如果堆数的异或和等于或值，那么 Bob 必胜，反之 Alice 必胜。

代码如下

```cpp
#include<bits/stdc++.h>
#define INF 0x3f3f3f3f
#define ll long long
#define il inline
#define fi first
#define se second
using namespace std;
int T,n;
void solve(){
	int val_or=0,val_xor=0;
	cin>>n;
	for(int i=1;i<=n;i++){
		int a; cin>>a;
		val_or|=a;
		val_xor^=a;
	}
	val_xor^=val_or;
	if(val_xor) cout<<"Alice\n";
	else cout<<"Bob\n";
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>T;
	while(T--) solve();
	return 0;
}
```

---

### 题解 9：题解：AT_arc208_a [ARC208A] Bitwise OR Game

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2025-10-16 11:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/swvf69iy

注意到这个游戏和标准 Nim 游戏本质区别就是，要保持每个二进制位都有 $1$。

而标准 Nim 游戏的结论是判断异或和是否为 $0$。证明考虑，全 $0$ 是败态，此时异或和为 $0$。如果初始局面异或和不为 $0$，先手每次调整到异或和为 $0$ 即可，此时后手必须要改东西导致回到异或和不为 $0$ 的局面。最后他一定会走到全 $0$ 态而无法改任何数。

我们把每个二进制位减掉一个，然后求剩下的异或和是否是 $0$ 即可。显然每个二进制位独立，相当于是判每个二进制位都出现了奇数次。不这么感性理解的话，可以类似上面的证明得到结论。

---

### 题解 10：题解：AT_arc208_a [ARC208A] Bitwise OR Game

- 作者：SFlyAer（UID 489890）
- 发布时间：2025-10-16 08:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j6ibp54n

如果只保留或中的位，就是可以减去任意，或不变小就可以。

发现最后不能操作就是，每一位只有一个数有值。对于不同的不限制的 Nim 游戏，sg 函数的值就是 $\bigoplus_{i=1}^n a_i$。

那么 “每一位只有一个数有值” 相当于，对于一些数，减去一些 $2^i$，并且减之前第 $i$ 位是 $1$。那么不会又进位退位。一共减掉 $2^k-1$，那么相对应发现 sg 异或 $2^k-1$。

---

