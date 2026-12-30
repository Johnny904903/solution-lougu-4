# AT_arc148_d [ARC148D] mod M Game

- 难度：省选/NOI−（difficulty=6）
- 标签：博弈论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc148_d

## 题目描述

黑板上写有 $2N$ 个整数 $A_1,\ A_2,\ \dots,\ A_{2N}$。另外，给定一个不小于 $2$ 的整数 $M$。

Alice 和 Bob 进行一个游戏。游戏由 Alice 先手，双方轮流进行如下操作，直到黑板上的数全部被消除：

- 选择一个数，将其从黑板上消去。

当游戏结束时，如果（Alice 消去的数的和）$\bmod\ M$ 与（Bob 消去的数的和）$\bmod\ M$ 相等，则 Bob 获胜，否则 Alice 获胜。

假设双方都采取最优策略，问最终谁会获胜？

## 输入格式

输入以如下格式从标准输入读入：

> $N$ $M$ $A_1$ $A_2$ $\dots$ $A_{2N}$

## 输出格式

如果 Alice 获胜，输出 `Alice`；如果 Bob 获胜，输出 `Bob`。

## 样例

### 样例输入 #1

```text
2 9
1 4 8 5
```

### 样例输出 #1

```text
Alice
```

### 样例输入 #2

```text
3 998244353
1 2 3 1 2 3
```

### 样例输出 #2

```text
Bob
```

## 提示

## 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $2 \leq M \leq 10^9$
- $0 \leq A_i \leq M - 1$
- 所有输入均为整数

## 样例解释 1

游戏的一个进行过程如下：

- Alice 消去 $1$。
- Bob 消去 $4$。
- Alice 消去 $5$。
- Bob 消去 $8$。

如此进行后，Alice 消去的数的和 $\bmod\ 9$ 为 $(1 + 5) \bmod 9 = 6$，Bob 消去的数的和 $\bmod\ 9$ 为 $(4 + 8) \bmod 9 = 3$，$6 \neq 3$，因此 Alice 获胜。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AT_arc148_d [ARC148D] mod M Game

- 作者：tokitsukaze（UID 236937）
- 发布时间：2026-06-12 18:24
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/cmv9aejj

参考了 AT 官方题解里的[这一篇](https://atcoder.jp/contests/arc148/editorial/4811)。

### Solution

设 $S_A$, $S_B$ 分别表示两个人拿的数的总和，$sum$ 为所有数的总和。

Bob 的获胜条件为：$S_A \equiv S_B \pmod m$。

又由于 $S_A+S_B=sum$，推出 $2 \times S_A \equiv sum \pmod m$。

将所有 $a_i$ 乘 $2$，问题转化成，令 Alice 拿走 $n$ 个数之和为 $newS_A$，如果 Bob 能够“操控” Alice 的操作，使得 $newS_A \equiv sum \pmod m$，Bob 就能赢。

考虑 Bob 如何”操控“。如果满足 $newS_A \equiv sum \pmod m$，说明 Bob 拿走另外 $n$ 个数之和 $newS_B$ 也会满足 $newS_B \equiv sum \pmod m$。也就是说，Bob 只要模仿 Alice 做镜像操作就能够**尽可能**地满足 $newS_A \equiv sum \pmod m$。

所以 Bob 要赢需要同时满足两个条件：

1. 每一步 Bob 都能够完成镜像操作。
2. $newS_A \equiv sum \pmod m$。

所以实现上只需要统计 $a_i \times 2 \bmod m$ 的出现次数的奇偶性，以及求出 $sum$ 和 $newS_A$ 进行判断。于是这个题就做完了。

---

可能会有人疑问：为什么要将所有 $a_i$ 乘 $2$？

如果不乘 $2$，Bob 在某一步无法进行镜像操作的时候，并不一定会直接输掉。Bob 可能可以进行”错位匹配“。这样的话就会使得情况变得复杂，需要进行一些分讨。例子就是：

```
2 4
0 1 2 3
```

$(0,2)$ 互相匹配，$(1,3)$ 互相匹配，这样做镜像操作总能使得 Bob 获胜。

另外根据其他题解 $2a \equiv 2b \pmod m$，推导出的匹配方式：$(x,x)$ 互相匹配，或者 $(x,x+\dfrac{m}{2})$ 匹配。把所有 $a_i$ 乘 $2$ 后，能把 $(x,x+\dfrac{m}{2})$ 这种匹配方式消除掉。相当于把所有 $a_i$ 乘 $2$ 后，剩下的匹配方式只有 $(x,x)$ 互相匹配，于是就变成了这个题解的做法。

### Code

[AC记录](https://atcoder.jp/contests/arc148/submissions/76597474)

:::success[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int INF=0x3f3f3f3f;
const ll LLINF=0x3f3f3f3f3f3f3f3fLL;
const int MAX=2e5+10;
int main()
{
	int n,m,i,x,ok,sum,now;
	scanf("%d%d",&n,&m);
	map<int,int> mp;
	sum=0;
	for(i=1;i<=2*n;i++)
	{
		scanf("%d",&x);
		sum=(sum+x)%m;
		mp[x*2%m]++;
	}
	ok=0;
	now=0;
	for(auto &it:mp)
	{
		if(it.second%2) ok=1;
		else now=(now+1LL*it.first*it.second/2)%m;
	}
	if(ok || now!=sum) puts("Alice");
	else puts("Bob");
	return 0;
}
```
:::

---

### 题解 2：「解题报告」[ARC148D] mod M Game

- 作者：APJifengc（UID 279652）
- 发布时间：2022-11-16 21:30
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/ucjy3vvz

部分参考了 [xiaolilsq dalao](https://www.cnblogs.com/lsq147/p/16687279.html) 的题解。

感觉 AtCoder 的博弈论都好nb啊，我真的是一个都想不出来。

------------------

首先我们考虑当仅剩下两个数字时，Bob 如何会赢。那么假设现在 Alice 取的数的和为 $x$，Bob 取的数的和为 $y$，剩下的两个数字为 $a$ 和 $b$，那么 Bob 会赢当且仅当 $x + a \equiv y + b \pmod m$ 且 $x + b \equiv y + a \pmod m$，那么可以得到一个 Bob 获胜的必要条件 $2a \equiv 2b \pmod m$。

那么这样的 $a,b$ 仅有可能是 $a=b$ 或者 $a \equiv b + \frac{m}{2} \pmod m$（当 $m$ 为偶数时）。

我们不妨考虑将这样的数看做一对。那么不难想出，如果所有的数都可以匹配成若干 $a=b$ 与偶数对 $a \equiv b + \frac{m}{2} \pmod m$，那么 Bob 就一定有必胜策略。Bob 的必胜策略就是每次 Alice 取一个数，Bob 取与之配对的数，这样最后两个和一定相等。

那么是否这个条件为 Bob 获胜的必要条件呢？考虑如果不满足以上的匹配，我们构造一种 Alice 的必胜策略，即可证明该条件为充要条件。

我们先能匹配的匹配，最后应该会剩下一些互不相等的数，且满足 $a \equiv b + \frac{m}{2} \pmod m$ 的数对只有 $0$ 或 $1$ 对。那么我们先让 Alice 随便选满足 $a \equiv b + \frac{m}{2} \pmod m$ 的其中一个数，如果没有那就随便选一个未匹配的数。

假如 Bob 选择了一个在匹配中的数，那么 Alice 可以直接选择与其向对应的数，如果 Bob 选择了一个不在匹配中的数，那么 Alice 也选不在里面的数。这样当不能匹配的数仅剩下两个时，这两个数一定不满足一开始所述的 $2a \equiv 2b \pmod m$ 条件，那么此时 Bob 一定不会获胜，也就是 Alice 一定能够获胜。

于是就可以证明上面的条件是充要的，于是只需要判断能否构成这样的匹配即可。

[code](https://atcoder.jp/contests/arc148/submissions/36538079)

---

### 题解 3：题解：AT_arc148_d [ARC148D] mod M Game

- 作者：ww0707（UID 2224278）
- 发布时间：2026-11-10 21:29
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/m54wkgg2

## Solution

显然博弈论，考虑从最后的局面开始分析这道题。

因为一共有 $2N$ 个数，所以不妨加上最后只有两个数分别为 $a$ 和 $b$。

并设当前两人分别拿的数之和为 $x$ 和 $y$。

那么作为先手的 Alice 肯定有两种选择，若两种选择都无法让 Alice 赢才会让 Bob 赢。

于是有 $a+x\equiv b+y\pmod{M}$ 并且 $b+x\equiv a+y\pmod{M}$ 时Bob 会赢。

于是可得有 $a-b\equiv b-a \pmod{M}$。

推得满足条件需要有 $a-b\equiv b-a \equiv 0 \pmod{M}$ 或者 $a-b\equiv b-a \equiv \frac{M}{2} \pmod{M}$。

那么不妨将满足条件的一对数 $a,b$ 称作为配对的。

所以后手每次去取先手取的数所对应的那个数即上面成为配对的数就是最优策略。

显然若两两相等的数抵消后，若还有数则必须满足第二项能匹配完，此时有 $M$ 为奇数时必定无解。

由于有 $a-b\equiv b-a \equiv \frac{M}{2} \pmod{M}$，所以为了最后的配对，必须满足第二种有偶数对。

接着考虑证明不满足时必定无解。

依旧先让两两能匹配的数抵消后，那么这时候先手不管是选什么后，都相当于与后手交换了真正的选取顺序，即 Alice 把必败的局面给了 Bob，则又回到了开始的问题，参考其他题解也有相当于 Alice 用 Bob 本来准备用来打败 Alice 的方法打败了 Bob。即先手也做能配对则配对的方法。

于是直接做即可，代码很短而且码风比较清奇就不展示了。

---

### 题解 4：题解：AT_arc148_d [ARC148D] mod M Game

- 作者：manboo（UID 1276888）
- 发布时间：2026-05-20 08:13
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/7y09ygbt

题意概述：

给定一个整数 $m$ 和 $2n$ 个小于 $m$ 的整数 $a_1,a_2,\dots,a_{2n}$。Alice 和 Bob 进行游戏，Alice 先手，双方轮流删除一个数，直到这 $2n$ 个数全部删除。游戏结束时，令 $s_a$ 表示 Alice 删除的数之和，$s_b$ 表示 Bob 删除的数之和。如果 $s_a\bmod M=s_b\bmod M$，则 Bob 获胜，否则 Alice 获胜。假设双方都采取最优策略，求最终谁会获胜。$1\le n\le2\times10^5,2\le m\le10^9,0\le a_i<m$。

不难发现，最终一定是 Alice 删除倒数第二个数，Bob 删除最后一个数。因此，设 Alice 删除倒数第二个数之前，删除的数之和为 $x$，Bob 删除最后一个数之前，删除的数之和为 $y$，最后剩下的两个数分别为 $a,b$。

那么，当且仅当 $x+a\equiv y+b\pmod m$ 且 $y+a\equiv x+b\pmod m$ 时，Alice 无论怎样选择都必败，故 Bob 必胜；否则 Alice 必胜。

两式相加：$x+y+2a\equiv x+y+2b\pmod m\Rightarrow 2a\equiv 2b\pmod m$。

由于 $a,b<m$，因此 $2a,2b<2m$，故 $2a\equiv 2b\pmod m$ 只会有三种情况（它们互不相交）：

- $2a=2b\Rightarrow a=b$。

- $2a+m\equiv 2b\pmod m\Rightarrow \left(a+\frac m2\right)\bmod m=b\operatorname{and}m=2k\left(k\in\mathbb{N^*}\right)$。

- $2a\equiv 2b+m\pmod m\Rightarrow a=\left(b+\frac m2\right)\bmod m\operatorname{and}m=2k\left(k\in\mathbb{N^*}\right)$。

考虑 Bob 必胜的情况，不难发现，当且仅当这 $2n$ 个数全部可以找到另一个数，使得它们之间满足以上三种条件之一，则 Bob 必胜；否则 Alice 必胜。因此，我们把以上三个条件推广到所有数。

$a=b$ 可以直接仍掉，因为 Alice 选择了 $a$，Bob 可以选择 $b$ 抵消。

后两个条件可以合并，即对于一个数对 $\left(a,b\right)$，不妨设 $a<b$，则 $\left(a+\frac m2\right)\bmod m=b$ 且 $m$ 为偶数。

只看剩余的两两不同的数：

- 如果不存在剩余的数，那么 Bob 必胜。

- 如果 $m$ 为奇数，那么必然不满足条件，此时 Alice 必胜。

- 如果存在一个数 $a$ 且不存在一个数 $\left(a+\frac m2\right)\bmod m$，那么必然不满足条件，此时 Alice 必胜。

特判完以上情况，仍然不能保证 Bob 必胜，因为每选一对数 $a,\left(a+\frac m2\right)\bmod m$，都会使 Alice 与 Bob 删除的数之和 $x,y$ 的差增加 $\frac m2$。因此，当且仅当数对 $a,\left(a+\frac m2\right)\bmod m$ 的个数为偶数时，$x,y$ 的差模 $m$ 才会为 $0$，即 $x\equiv y\pmod m$，此时 Bob 必胜；否则，最终 $x,y$ 的差必然是 $\frac m2$，此时 Alice 必胜。

然后就是代码了：

```c++
int n,m;
set<int> s;
int main()
{
	n=read(),m=read();
	for(int i=1;i<=(n<<1);i++)
	{
		int num=read();
		if(s.find(num)==s.end()) s.insert(num);
		else s.erase(num);
		// 抵消掉相同的数 
	}
	if(s.empty()) puts("Bob");
	else
	{
		// 此时剩余两两不同的数 
		if(m&1) puts("Alice");
		else
		{
			// 此时m为偶数 
			int cnt=0;
			for(auto num:s)
			{
				if(s.find((num+(m>>1))%m)==s.end())
				{
					puts("Alice");
					return 0;
				}
				cnt++;
			}
			// 此时cnt表示满足条件的数的个数，除以2才是数对的个数 
			cnt>>=1;
			if(cnt&1) puts("Alice");
			else puts("Bob");
		}
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc148_d [ARC148D] mod M Game

- 作者：CuBalloon（UID 1389753）
- 发布时间：2026-06-13 22:57
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/rq1880gd

我们记 $c$ 为 Alice 消去的数的和减去 Bob 消去的数的和。那么 Bob 的目标就是最后让 $c \equiv 0 \pmod M$，Alice 相反。     
我们把一轮操作中被选择的数记作数对，对于一类操作序列 $(a_1,b_1),(a_2,b_2),\cdots,(a_n,b_n)$，记 $t_i=a_i-b_i$，那么每轮操作中 Alice 都可以决定先取 $a_i$ 还是 $b_i$，即决定 $c \leftarrow c+t_i$ 还是 $c \leftarrow c-t_i$。

倒着思考 Bob 必胜的情况。   
对于第 $n$ 轮操作，为了让 Alice 无论怎样都能 $c \equiv 0 \pmod M$，有两种情况：    
1. 前面操作后 $c \equiv 0 \pmod M$，且 $t_i \equiv 0 \pmod M$。   
2. 满足 $M$ 为偶数，前面操作后 $c \equiv \frac{m}{2} \pmod M$，且 $t_i \equiv \frac{m}{2} \pmod M$。

继续倒着推我们便可以发现必胜的情况了：    
- 对于任意 $i$，$t_i \equiv 0 \pmod M$ 或 $t_i \equiv \frac{m}{2} \pmod M$。
- $t_i \equiv \frac{m}{2} \pmod M$ 的情况为偶数。

于是我们也可以发现，不规定操作这些数对的顺序，Bob 依旧有必胜策略：Alice 每取走一个数就把它所在数对的另一个数取走。

总结一下，只要我们能划分出 $n$ 个数对，每个数对中的数要么相等，要么差 $\frac{m}{2}$，且差 $\frac{m}{2}$ 的数对个数有偶数个，Bob就有必胜策略。     
满足后者的两个完全相同的数对可等价替换为满足前者的两个数对。因此先一直去除前者的数对，再判断剩下的数是不是可分为两两差 $\frac{m}{2}$ 即可。这题做完啦！

---

### 题解 6：题解：AT_arc148_d [ARC148D] mod M Game

- 作者：Kibrel（UID 1730045）
- 发布时间：2026-07-27 10:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/bexghx7y

如果通过审核了这会是我的第一篇题解。

我们注意到先手胜利是不好判断的，那么我们就可以去判断后手是否能够胜利。

当
$
A \equiv B \pmod m
$
的时候后手可以胜利， 而且必然有 $A + B \equiv \sum a_i \pmod m$ 。

然后你可以得到本题最重要的性质：

$$
2A \equiv 2B \equiv \sum a_i \pmod m
$$

我们作为后手，需要保证这个性质且做到每一步都能够跟随先手。也就是说, 需要保证 $2a_i \bmod m$ 的个数是偶数个，我们必然可以做到跟随先手令 $A \equiv B$ 。

于是我们需要判断：

1. $cnt(2a_i \bmod m)$ 的个数均为偶数个。
2. $2A \equiv \sum a_i \pmod m$。

均满足，后手胜利。否则先手胜利。

Talk is cheap, show you the code.

```cpp
#include <bits/stdc++.h>
using namespace std;

namespace OI {

#define int long long
#define endl "\n"

int n, m;
map<int, int> bucket;

void main() {
    cin >> n >> m;
    int sum = 0;
    for (int i = 1; i <= 2 * n; i++) {
        int a;
        cin >> a;
        sum = (sum + a) % m;
        bucket[2 * a % m]++;
    } 
    int newS = 0;
    for (auto p : bucket) {
        if (p.second & 1) {
            puts("Alice");
            return;
        }
        newS = (newS + p.first * p.second / 2) % m;
    }
    if (newS == sum)
        puts("Bob");
    else
        puts("Alice");
}

#undef int
#undef endl

}

int main() {
    cin.tie(0), cout.tie(0);
    ios::sync_with_stdio(0);

    OI::main();

    return 0;
}
```

---

