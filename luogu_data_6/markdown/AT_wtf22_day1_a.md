# AT_wtf22_day1_a Save the Monsters

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_wtf22_day1_a

## 题目描述

你拥有 $N$ 只编号从 $1$ 到 $N$ 的怪兽。

有一位勇者前来讨伐你的怪兽。勇者将在接下来的 $M$ 个回合中对怪兽发起攻击。在第 $i$ 回合，勇者可以选择以下两种行动之一：

- 消耗 $1$ 点 MP 攻击怪兽 $X_i$。只有当怪兽 $X_i$ 还存活且勇者的 MP 不小于 $1$ 时，才能进行此操作。
- 什么都不做。

如果勇者进行了攻击，你可以对该攻击做出以下两种应对：

- 消耗 $1$ 点 MP 保护怪兽 $X_i$。只有当你的 MP 不小于 $1$ 时，才能进行此操作。
- 什么都不做。在这种情况下，怪兽 $X_i$ 会死亡。

在第一个回合开始前，勇者拥有 $A$ 点 MP，你拥有 $B$ 点 MP。此外，勇者和你都完全知晓 $N, M, A, B, X_i$ 的所有数值。请你求出满足以下条件的最大整数 $k$：

- 无论勇者采取何种行动策略，只要你采取最优策略，最终都能保证至少有 $k$ 只怪兽存活。

## 输入格式

输入通过标准输入按以下格式给出：

> $N$ $M$ $A$ $B$ $X_1$ $X_2$ $\cdots$ $X_M$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
2 3 2 1
1 2 1
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
2 6 3 2
1 1 1 2 2 2
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
100 1 1 1
100
```

### 样例输出 #3

```text
100
```

### 样例输入 #4

```text
6 20 16 5
5 6 1 3 2 1 4 3 2 4 1 4 4 6 3 3 5 2 2 2
```

### 样例输出 #4

```text
2
```

## 提示

### 限制条件

- $1 \leq N, M \leq 250000$
- $1 \leq B \leq A \leq M$
- $1 \leq X_i \leq N$
- 所有输入均为整数。

### 样例解释 1

你一定可以保证至少有 $1$ 只怪兽存活。以下是可能的流程示例：

- 第 $1$ 回合：勇者攻击怪兽 $1$。
- 你什么都不做，怪兽 $1$ 死亡。
- 第 $2$ 回合：勇者攻击怪兽 $2$。
- 你保护怪兽 $2$。
- 第 $3$ 回合：勇者什么都不做。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：Save the Monsters

- 作者：佬头（UID 497508）
- 发布时间：2024-07-26 11:42
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/h4x1dloo

## Description
你的对手（初始 MP 为 $A$）将用 $M$ 个回合来攻击你（初始 MP 为 $B$）饲养的 $N$ 只宠物。在第 $i$ 个回合，他**选定**了宠物 $X_i$：
- **选择**消耗 $1$ MP 来攻击宠物 $X_i$（他至少有 $1$ MP 且宠物 $X_i$ 存活）；
  - 此时你可以消耗 $1$ MP 来保护宠物 $X_i$（你至少有 $1$ MP），否则宠物将死亡。
- **选择**什么都不做。

通过适当的策略，保证无论对手如何行动，你都可以让至少 $k$ 个宠物存活。求最大整数 $k$。

## Solution
无论对手如何行动，等价于对手会采取**最优策略**。

显然对手有 $\left(A-B\right)$ MP 的可操作空间（有至少 $\left(A-B\right)$ 次攻击可以保证不被保护掉），但最终结果取决于 $X_i$ 的种类数（毕竟一只宠物仅能被杀死一次），那么策略就是尽量使对手可操作的 $X_i$ 的**种类数最少**。

而我们则有 $B$ MP 的可操作空间，那么策略就是挑出部分**被选定**次数 $C_i$ 较少的 $K$ 只宠物并**一直保护**他们，使得 $K$ 最大的同时他们的总次数 $\sum_{i=1}^{K} C_i'\le A$。

将上述两种情况合并，则在剩余的 $\left(N-K\right)$ 只宠物中，对手有 $\left(A-B\right)$ MP 的可操作空间，答案就是 $N-\min\left\{N-K,A-B\right\}$，即 $\max\left\{K,N-A+B\right\}$。

统计完次数 $C_i$ 后用一个计数排序就可以了，代码时间复杂度 $\mathcal O(N+M)$。

## Code
```cpp
#include <iostream>
using namespace std;
const int N = 250005;
int n, m, a, b, x[N], cnt[N], ans;
int read(){
	int x = 0;
	char a = getchar();
	while(a < '0' || '9' < a) a = getchar();
	while('0' <= a && a <= '9') x = (x << 1) + (x << 3) + (a ^ 48), a = getchar();
	return x;
}
void write(int x){
	if(x > 9) write(x / 10);
	putchar(x % 10 | 48);
}
int main(){
	n = read(), m = read(), a = read(), b = read();
	if(a == b) return write(n), 0;
	a -= b;
	for(int i = 1; i <= m; ++ i) ++ x[read()];
	for(int i = 1; i <= n; ++ i) ++ cnt[x[i]];
	for(int i = 0; ; ++ i)
		if(b >= cnt[i] * i) ans += cnt[i], b -= cnt[i] * i;
		else{
			ans += b / i;
			break;
		}
	write(n - a > ans? n - a: ans);
	return 0;
}
```

---

### 题解 2：题解：AT_wtf22_day1_a Save the Monsters

- 作者：stripe_python（UID 928879）
- 发布时间：2026-06-12 19:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/52ank0ac

## [AT_wtf22_day1_a Save the Monsters](https://www.luogu.com.cn/problem/AT_wtf22_day1_a)

> A 和 B 进行博弈。B 拥有 $n$ 个怪兽，编号从 $1$ 到 $n$。A 的生命值为 $a$，B 的生命值为 $b$。
>
> 在接下来 $m$ 轮中，A 第 $i$ 轮可以选择以下两种行动之一：
> - 放弃操作。
>   
> - 若 $a \ge 1$ 且怪兽 $x_i$ 存活，则令 $a \gets a-1$ 并攻击怪兽 $x_i$。
>
>   
>   若 A 选择攻击，B 可以选择以下两种行动之一：
>   - 放弃操作，此时怪兽 $x_i$ 死亡。
>   - 若 $b \ge 1$，令 $b \gets b-1$ 并保护怪兽 $x_i$。
>
> A 和 B 都知晓所有信息，且绝顶聪明。记最终存活的怪兽数目为 $k$，A 希望最小化 $k$，B 希望最大化 $k$。求出这个 $k$。
>
> $n,m \le 2.5 \times 10^5$，2 秒，1024 MB。


我们站在 B 的角度思考问题。观察到一个性质：如果 B 选择保护怪兽 $i$，则在之后怪兽 $i$ 遭遇攻击的所有轮次，B 都必须保护 $i$，否则之前的保护无意义。

另一方面，A 的攻击必然有 $a-b$ 次无法防御，也即 $k$ 的上界是 $n-(a-b)$。

考虑贪心。求出怪兽 $i$ 被攻击的次数 $c_i$，按 $c_i$ 升序排序，并将 $b$ 次保护尽可能分配给 $c_i$ 较小的怪兽，容易说明正确性。

此时 A 的最优策略是将未被保护的怪兽全部击杀。容易计算此时的 $k$。

复杂度 $O(n \log n)$。

:::::info[代码]

```cpp line-numbers
const int N = 2.5e5 + 5;
int n, m, a, b, c[N];

void _main() {
    cin >> n >> m >> a >> b;
    for (int i = 1, x; i <= m; i++) cin >> x, c[x]++;
    sort(c + 1, c + n + 1);
    int s = 0, v = 0;
    for (int i = 1; i <= n; i++, v++) {
        s += c[i];
        if (s > b) break;
    }
    cout << n - min(n - v, a - b);
}
```

:::::

---

### 题解 3：题解：AT_wtf22_day1_a Save the Monsters

- 作者：_AyachiNene（UID 754502）
- 发布时间：2025-03-23 11:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v8rduee5

# 思路：
由于每个怪物的价值是一样的，首先有容易想到两个贪心：

1. 防守的优先防守能被砍的次数少的。如果把被砍的次数多的给对面砍，这个怪物死了后就不能再砍了，相当于浪费攻击的人的攻击的机会。
2. 攻击的优先砍能被砍次数少的。和上面相似的，次数少的错过了就砍不到了，次数多了先跳过一次，下次再砍是一样的。

发现两个人贪心策略是相同的，所以可以同时贪心去做。排个序再模拟就做完了。

# Code：

```cpp
#include<bits/stdc++.h>
using namespace std;
namespace IO
{
	char buff[1<<21],*p1=buff,*p2=buff;
	char getch(){return p1==p2&&(p2=((p1=buff)+fread(buff,1,1<<21,stdin)),p1==p2)?EOF:*p1++;}
	template<typename T>void read(T &x){char ch=getch();int fl=1;x=0;while(ch>'9'||ch<'0'){if(ch=='-')fl=-1;ch=getch();}while(ch<='9'&&ch>='0'){x=x*10+ch-48;ch=getch();}x*=fl;}
	template<typename T>void read_s(T &x){x="";char ch=getch();while(!(ch>='a'&&ch<='z')&&!(ch>='A'&&ch<='Z'))ch=getch();while((ch>='a'&&ch<='z')||(ch>='A'&&ch<='Z')){x+=ch;ch=getch();}}
	template<typename T,typename ...Args>void read(T &x,Args& ...args){read(x);read(args...);}
	char obuf[1<<21],*p3=obuf;
	void putch(char ch) {if(p3-obuf<(1<<21))*p3++=ch;else fwrite(obuf,p3-obuf,1,stdout),p3=obuf,*p3++=ch;}
	char ch[100];
	template<typename T>void write(T x) {if(!x)return putch('0');if(x<0)putch('-'),x*=-1;int top=0;while(x)ch[++top]=x%10+48,x/=10;while(top)putch(ch[top]),top--;}
	template<typename T,typename ...Args>void write(T x,Args ...args) {write(x);putch(' ');write(args...);}
	void put(string s){for(int i=0;i<s.size();i++)putch(s[i]);}
	void flush(){fwrite(obuf,p3-obuf,1,stdout);}
}
using namespace IO;
int n,m,a,b;
int cnt[250005];
int main()
{
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	read(n,m,a,b);
	for(int i=1;i<=m;i++)
	{
		int x;read(x);
		++cnt[x];
	}
	sort(cnt+1,cnt+n+1);
	int ans=0;
	for(int i=1;i<=n;i++)
		if(cnt[i])
		{
			if(a<=b) break;
			if(b>=cnt[i]) a-=cnt[i],b-=cnt[i];
			else a-=b+1,++ans,b=0;
		}
	write(n-ans);
	flush();
	return 0;
}
```

---

### 题解 4：题解：AT_wtf22_day1_a Save the Monsters

- 作者：_Cheems（UID 514283）
- 发布时间：2024-12-29 13:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n3hoxw1j

无论如何，英雄都会有 $a-b$ 个操作不被抵消。一个简单的想法是会有 $\min(n,a-b)$ 个怪兽被杀死。但是我们可以保护一些怪兽，使得留给英雄的怪兽数量最小化。

显然，保护一个怪物就必须全程保护它，否则等于没保护。易得贪心：按照怪物被攻击次数（需要保护次数）排序，从小到大保护。

按照上述策略保护怪兽 $p_1\dots p_k$，假如英雄攻击当中的怪兽就防御；否则判断防御后能否保证 $p_1\dots p_k$ 可被保护，再进行防御。这样答案就是 $n-\min(k,a-b)$。

复杂度 $O(n\log n)$，桶排即可线性。
#### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;

const int N = 3e5 + 5;
int n, m, x, buc[N], a, b;

signed main(){
	cin >> n >> m >> a >> b;
	for(int i = 1; i <= m; ++i) scanf("%d", &x), ++buc[x];
	int cnt = 0;
	sort(buc + 1, buc + 1 + n);
	for(int i = 1, s = 0; i <= n; ++i){
		s += buc[i];
		if(s > b) break;
		++cnt;
	}
	cout << n - min(n - cnt, a - b);
	return 0;
}

```

---

### 题解 5：Save the Monsters题解

- 作者：ljy_luogu（UID 511614）
- 发布时间：2023-12-30 22:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8bbuwgo3

[题目传送门](https://www.luogu.com.cn/problem/AT_wtf22_day1_a)

首先思考最简单的策略，即只要英雄攻击就防御（有 $MP$ 的情况下），此时 $\max(N+B-A,0)$ 只怪物就能存活下来。

[此时的代码](https://www.luogu.com.cn/record/141492415)

但这样我们会发现连样例都过不了，所以思考应该防御英雄的哪些攻击。

假设 $cnt_i$ 是怪物 $i$ 被攻击的总次数。把 $cnt$ 从小到大排序，如果前 $\sum_{i = 1}^{ans} cnt_i$ 的总和小于 $B$，则可以使 $ans$ 只怪物存活下来（只在这 $ans$ 只怪物受到攻击时防御）。

此时 $ans$ 就是存活怪物数量的最小值。证明如下：

证：反证法，假设有一种防御方案使得存活下来怪物比 $ans$ 多，易知不可能在使前 $ans$ 个 $cnt_i$ 最小的怪物存活的同时使另外一个怪物存活下来，故至少不防御前 $ans$ 个 $cnt_i$ 最小的怪物中的一个，假设为不防御 $cnt_p$ 而去防御 $cnt_q$（$q \gt p$）则所需的 $MP$ 必然不变或更多，则现在这种方案下存活下来的怪物数量必然小于等于之前那种方案存活下来的怪物数量，与假设矛盾，证毕。

所有计算都可以在 $O(N+M)$ 时间内完成。

[现在 AC 的代码](https://www.luogu.com.cn/record/141492546)

---

